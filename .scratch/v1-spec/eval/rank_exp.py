#!/usr/bin/env python3
"""Retrieval-quality experiment: BM25 (notes / passages), blink-8M, arctic-embed-xs, and blends.

Run with: HF_HOME=... venv/bin/python -B rank_exp.py   (writes results.md next to this file)
"""
import json, math, os, re, sys, time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

EVAL = Path("/home/ppramanik62/projects/stable/vault-search-engine/.scratch/v1-spec/eval")
sys.path.insert(0, str(EVAL))
import check  # noqa: E402  (Vault, section, split_frontmatter, terms)

HERE = Path(__file__).resolve().parent
CACHE = HERE / "cache"
CACHE.mkdir(exist_ok=True)
VAULTS = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "vault-search-eval"
NAMES = ["de-wiki", "blue-book", "tldr"]
KINDS = ["keyword", "paraphrase", "no-overlap"]
WORD = re.compile(r"[A-Za-z0-9]+")
HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
TOPN = 100
OUT = []


def say(s=""):
    print(s, flush=True)
    OUT.append(s)


def nwords(s):
    return len(WORD.findall(s))


# ---------------------------------------------------------------- passages
def parse_sections(body):
    """Sections in order: dict(level, path[list], heading, units[list of (prose, full)]). Fenced code is one unit."""
    secs = [dict(level=0, path=[], heading=None, lines=[])]
    stack = []  # (level, text)
    in_code = False
    for line in body.split("\n"):
        if FENCE.match(line):
            in_code = not in_code
            secs[-1]["lines"].append((line, True))
            continue
        m = None if in_code else HEAD.match(line)
        if m:
            lvl, txt = len(m.group(1)), LINK.sub(r"\1", m.group(2)).strip()
            while stack and stack[-1][0] >= lvl:
                stack.pop()
            stack.append((lvl, txt))
            secs.append(dict(level=lvl, path=[t for _, t in stack], heading=txt, lines=[]))
        else:
            secs[-1]["lines"].append((line, in_code))
    # split each section's lines into paragraph units; fenced block stays inside one unit
    for s in secs:
        units, cur_p, cur_f, code_open = [], [], [], False
        for line, is_code in s["lines"]:
            if FENCE.match(line):
                code_open = not code_open
                cur_f.append(line)
                continue
            if not code_open and not line.strip():
                if cur_f:
                    units.append(("\n".join(cur_p), "\n".join(cur_f)))
                cur_p, cur_f = [], []
                continue
            cur_f.append(line)
            if not code_open:
                cur_p.append(line)
        if cur_f:
            units.append(("\n".join(cur_p), "\n".join(cur_f)))
        s["units"] = units
        del s["lines"]
    if not secs[0]["units"]:
        secs = secs[1:]
    return secs


def parent(path):
    return tuple(path[:-1])


def note_passages(note, text):
    """Apply the index design's passage rule. Returns list of dict(title, path, prose, full, secs)."""
    fm, body = check.split_frontmatter(text)
    title = Path(note).stem
    secs = parse_sections(body)
    for i, s in enumerate(secs):
        s["idx"] = i
        s["prose_words"] = sum(nwords(p) for p, _ in s["units"])
    # merge short sections forward into the next section under the same parent (sibling or descendant)
    groups, pending = [], []
    for i, s in enumerate(secs):
        pending.append(s)
        nxt = secs[i + 1] if i + 1 < len(secs) else None
        words = sum(x["prose_words"] for x in pending)
        first = pending[0]
        same_parent = nxt is not None and tuple(nxt["path"][: len(first["path"]) - 1]) == parent(first["path"]) \
            and len(nxt["path"]) >= len(first["path"])
        if words < 30 and same_parent:
            continue
        groups.append(pending)
        pending = []
    out = []
    for g in groups:
        host = g[-1]
        units = []
        for s in g:
            if s is not host and s["heading"]:  # keep merged headings' text inside the passage
                units.append((s["heading"], s["heading"]))
            units.extend(s["units"])
        sec_ids = {s["idx"] for s in g}
        # split long groups at paragraph breaks, cap ~200 prose words
        chunks, cur, cw = [], [], 0
        for p, f in units:
            w = nwords(p)
            if cur and cw + w > 200:
                chunks.append(cur)
                cur, cw = [], 0
            cur.append((p, f))
            cw += w
        if cur or not chunks:
            chunks.append(cur)
        for c in chunks:
            out.append(dict(note=note, title=title, path=host["path"],
                            prose="\n\n".join(p for p, _ in c if p.strip()),
                            full="\n\n".join(f for _, f in c), secs=sec_ids))
    return out, secs, fm


def fm_aliases_tags(fm):
    vals, key = [], None
    for line in fm.split("\n"):
        m = re.match(r"^([A-Za-z_-]+)\s*:\s*(.*)$", line)
        if m:
            key = m.group(1).lower()
            v = m.group(2).strip()
            if key in ("aliases", "alias", "tags", "tag") and v:
                vals += [x.strip(" '\"#") for x in v.strip("[]").split(",")]
            continue
        m = re.match(r"^\s*-\s*(.*)$", line)
        if m and key in ("aliases", "alias", "tags", "tag"):
            vals.append(m.group(1).strip(" '\"#"))
    return " ".join(v for v in vals if v)


def heading_subtree(secs, heading):
    """Indices of the first section whose heading equals `heading` plus its descendants."""
    for i, s in enumerate(secs):
        if s["heading"] == heading:
            ids = {i}
            for t in secs[i + 1:]:
                if t["level"] and t["level"] <= s["level"]:
                    break
                ids.add(t["idx"])
            return ids
    return None


# ---------------------------------------------------------------- BM25 over fields
class BM25F:
    def __init__(self, docs, weights, k1=1.2, b=0.75):
        """docs: list of dict field->text. Weighted-tf BM25 (equivalent to repeating field tokens)."""
        self.k1, self.b = k1, b
        self.tf, self.len = [], np.zeros(len(docs))
        df = Counter()
        for i, d in enumerate(docs):
            c = Counter()
            for f, w in weights.items():
                for t in check.terms(d.get(f, "")):
                    c[t] += w
            self.tf.append(c)
            self.len[i] = sum(c.values())
            df.update(c.keys())
        self.avg = self.len.mean()
        n = len(docs)
        self.idf = {t: math.log(1 + (n - d + 0.5) / (d + 0.5)) for t, d in df.items()}
        self.post = defaultdict(list)
        for i, c in enumerate(self.tf):
            for t, v in c.items():
                self.post[t].append((i, v))

    def scores(self, query):
        s = np.zeros(len(self.tf))
        q = set(check.terms(query))
        for t in q:
            if t not in self.idf:
                continue
            idf = self.idf[t]
            for i, v in self.post[t]:
                s[i] += idf * v * (self.k1 + 1) / (v + self.k1 * (1 - self.b + self.b * self.len[i] / self.avg))
        maxpos = sum(self.idf.get(t, 0) * (self.k1 + 1) for t in q)
        return s, maxpos


# ---------------------------------------------------------------- embedding
def embed_blink(texts, tag):
    f = CACHE / f"blink_{tag}.npy"
    if f.exists():
        return np.load(f), None
    m = blink_model()
    m.encode(texts[:256])  # warm-up
    t0 = time.time()
    e = m.encode(texts, batch_size=1024, show_progress_bar=False)
    dt = time.time() - t0
    e = e / np.maximum(np.linalg.norm(e, axis=1, keepdims=True), 1e-9)
    np.save(f, e)
    return e, len(texts) / dt


_arctic = None
_blink = None


def blink_model():
    global _blink
    if _blink is None:
        from model2vec import StaticModel
        _blink = StaticModel.from_pretrained("minishlab/blink-8M")
    return _blink



def arctic():
    global _arctic
    if _arctic is None:
        import torch
        torch.set_num_threads(os.cpu_count())
        from sentence_transformers import SentenceTransformer
        _arctic = SentenceTransformer("Snowflake/snowflake-arctic-embed-xs", device="cpu")
    return _arctic


def embed_arctic(texts, tag):
    f = CACHE / f"arctic_{tag}.npy"
    if f.exists():
        return np.load(f), None
    m = arctic()
    # sort by length for efficient batching
    order = np.argsort([len(t) for t in texts])
    t0 = time.time()
    e = m.encode([texts[i] for i in order], batch_size=32, normalize_embeddings=True, show_progress_bar=False)
    dt = time.time() - t0
    out = np.zeros_like(e)
    out[order] = e
    np.save(f, out)
    return out, len(texts) / dt


# ---------------------------------------------------------------- metrics
def note_rank_from_passages(pscore, pnote, candidates=None):
    """Note score = best passage score. candidates: passage indices to consider (others ignored)."""
    best = {}
    idx = range(len(pscore)) if candidates is None else candidates
    for i in idx:
        s = pscore[i]
        if s <= 0 and candidates is None:
            continue
        n = pnote[i]
        if n not in best or s > best[n]:
            best[n] = s
    return sorted(best, key=best.get, reverse=True)


def note_metrics(ranked, rel):
    g2 = {j["note"] for j in rel if j["grade"] == 2}
    gains = {j["note"]: j["grade"] for j in rel}
    top = ranked[:10]
    rank = next((i for i, n in enumerate(top, 1) if n in g2), None)
    dcg = sum(gains.get(n, 0) / math.log2(i + 1) for i, n in enumerate(top, 1))
    ideal = sorted(gains.values(), reverse=True)[:10]
    idcg = sum(g / math.log2(i + 1) for i, g in enumerate(ideal, 1))
    full_rank = next((i for i, n in enumerate(ranked, 1) if n in g2), None)
    return dict(r1=rank == 1, r10=rank is not None, mrr=1 / rank if rank else 0, ndcg=dcg / idcg, rank=full_rank)


def agg(ms):
    n = len(ms)
    return {k: sum(m[k] for m in ms) / n for k in ("r1", "r10", "mrr", "ndcg")} | {"n": n}


# ---------------------------------------------------------------- load
def load_vault(name):
    v = check.Vault(VAULTS / name / check.ROOTS[name])
    P, SECS, FM = [], {}, {}
    for note, text in v.notes.items():
        ps, secs, fm = note_passages(note, text)
        P += ps
        SECS[note], FM[note] = secs, fm
    rows = check.load(EVAL / "queries" / f"{name}.jsonl")
    return v, P, SECS, FM, rows


def fmt_table(title, results):
    """results: {method: {(vault, kind): agg}}"""
    say(f"\n### {title}\n")
    say("| method | vault | kind | n | R@1 | R@10 | MRR@10 | nDCG@10 |")
    say("|---|---|---|---|---|---|---|---|")
    for meth, r in results.items():
        for (vname, kind), a in r.items():
            say(f"| {meth} | {vname} | {kind} | {a['n']} | {a['r1']:.2f} | {a['r10']:.2f} | {a['mrr']:.2f} | {a['ndcg']:.2f} |")


def main():
    data = {n: load_vault(n) for n in NAMES}
    say("# Ranking experiment results\n")
    say("## Passage counts\n")
    say("| vault | notes | passages | median prose words/passage | passages with no prose (code only) |")
    say("|---|---|---|---|---|")
    for n, (v, P, *_ ) in data.items():
        w = sorted(nwords(p["prose"]) for p in P)
        say(f"| {n} | {len(v.notes)} | {len(P)} | {w[len(w)//2]} | {sum(1 for x in w if x == 0)} |")

    # per-query score arrays for every method: S[method][vault] = list of (pscores ndarray) ; plus per-query ranked notes
    methods = {}  # name -> {vault: [ (ranked_notes, passage_scores or None) per query ]}
    tput = {}
    for name, (v, P, SECS, FM, rows) in data.items():
        pnote = [p["note"] for p in P]
        docs = []
        for p in P:
            docs.append(dict(title=p["title"], path=" ".join(p["path"]), body=p["full"],
                             alias=fm_aliases_tags(FM[p["note"]])))
        bm_plain = BM25F(docs, dict(title=1, path=1, body=1))
        bm_boost = BM25F(docs, dict(title=3, path=2, body=1))
        bm_alias = BM25F(docs, dict(title=3, path=2, body=1, alias=3))
        pre = [f"{p['title']}" + (" > " + " > ".join(p["path"]) if p["path"] else "") + "\n\n" + p["prose"] for p in P]
        raw = [p["prose"] for p in P]
        e_pre, tp1 = embed_blink(pre, name + "_pre")
        e_raw, _ = embed_blink(raw, name + "_raw")
        if tp1:
            tput.setdefault("blink-8M", []).append((name, len(P), tp1))
        qe = blink_model().encode([r["query"] for r in rows])
        qe = qe / np.maximum(np.linalg.norm(qe, axis=1, keepdims=True), 1e-9)
        data[name] = (v, P, SECS, FM, rows, pnote, dict(bm_plain=bm_plain, bm_boost=bm_boost, bm_alias=bm_alias),
                      dict(blink_pre=e_pre, blink_raw=e_raw), qe, pre)
        tm = 0
        methods.setdefault("bm25-notes", {})[name] = []
        for r in rows:
            methods["bm25-notes"][name].append((v.bm25(r["query"]), None, None))
        for key, bm in (("bm25-pass", bm_plain), ("bm25-pass-boost", bm_boost), ("bm25-pass-boost+alias", bm_alias)):
            methods.setdefault(key, {})[name] = []
            for r in rows:
                s, mx = bm.scores(r["query"])
                methods[key][name].append((note_rank_from_passages(s, pnote), s, mx))
        for key, E in (("blink-prefix", e_pre), ("blink-noprefix", e_raw)):
            methods.setdefault(key, {})[name] = []
            for qi, r in enumerate(rows):
                s = E @ qe[qi]
                methods[key][name].append((note_rank_from_passages(s - s.min() + 1e-6, pnote), s, None))

    def evaluate(meth):
        res, per = {}, {}
        for name in NAMES:
            rows = data[name][4]
            for kind in KINDS:
                ms = [note_metrics(methods[meth][name][i][0], r["relevant"]) for i, r in enumerate(rows) if r["kind"] == kind]
                res[(name, kind)] = agg(ms)
            res[(name, "all")] = agg([note_metrics(methods[meth][name][i][0], r["relevant"]) for i, r in enumerate(rows)])
        allm = [note_metrics(methods[meth][n][i][0], r["relevant"]) for n in NAMES for i, r in enumerate(data[n][4])]
        res[("ALL", "all")] = agg(allm)
        for k in KINDS:
            res[("ALL", k)] = agg([note_metrics(methods[meth][n][i][0], r["relevant"]) for n in NAMES
                                   for i, r in enumerate(data[n][4]) if r["kind"] == k])
        return res

    def passage_hits(meth):
        """hit@1/hit@5 over passages for queries with a heading."""
        h1 = h5 = n = 0
        for name in NAMES:
            v, P, SECS, FM, rows = data[name][:5]
            for i, r in enumerate(rows):
                tgt = [(j["note"], heading_subtree(SECS[j["note"]], j["heading"])) for j in r["relevant"]
                       if j["grade"] == 2 and j.get("heading")]
                if not tgt:
                    continue
                s = methods[meth][name][i][1]
                if s is None:
                    continue
                order = np.argsort(-s)[:5]
                hit = [any(P[p]["note"] == nt and P[p]["secs"] & ids for nt, ids in tgt) for p in order]
                n += 1
                h1 += hit[0]
                h5 += any(hit)
        return (h1 / n, h5 / n, n) if n else (None, None, 0)

    # ------------------------------------------------ blends
    def blend(bmkey, emkey, kind, param, embmethods=None):
        em = embmethods or methods
        out = {}
        for name in NAMES:
            pnote = data[name][5]
            out[name] = []
            for qi in range(len(data[name][4])):
                _, sb, mx = methods[bmkey][name][qi]
                _, se, _ = em[emkey][name][qi]
                tb = np.argsort(-sb)[:TOPN]
                tb = tb[sb[tb] > 0]
                te = np.argsort(-se)[:TOPN]
                te = te[se[te] > -500]
                fused = np.zeros(len(sb))
                if kind == "rrf":
                    for r, p in enumerate(tb, 1):
                        fused[p] += 1 / (param + r)
                    for r, p in enumerate(te, 1):
                        fused[p] += 1 / (param + r)
                    cand = np.union1d(tb, te)
                else:
                    cand = np.union1d(tb, te)
                    b, e = sb[cand], se[cand]
                    if kind == "minmax":
                        bn = (b - b.min()) / (b.max() - b.min()) if b.max() > b.min() else np.zeros_like(b)
                        en = (e - e.min()) / (e.max() - e.min()) if e.max() > e.min() else np.zeros_like(e)
                    elif kind == "top":
                        bn = b / sb.max() if sb.max() > 0 else np.zeros_like(b)
                        en = e
                    elif kind == "maxpos":
                        bn = b / mx if mx > 0 else np.zeros_like(b)
                        en = e
                    fused[cand] = param * bn + (1 - param) * en
                # shift so candidates are positive; non-candidates excluded
                full = np.full(len(sb), -1e9)
                full[cand] = fused[cand]
                ranked = note_rank_from_passages(full, pnote, candidates=cand)
                out[name].append((ranked, full, None))
        return out

    say("\n## Single methods (note level)\n")
    say("Note score = best passage score. R@1/R@10/MRR@10 count grade-2 notes only; nDCG@10 uses gain = grade (2 or 1), log2 discount, ideal from labels.")
    single = ["bm25-notes", "bm25-pass", "bm25-pass-boost", "bm25-pass-boost+alias", "blink-prefix", "blink-noprefix"]
    R = {m: evaluate(m) for m in single}
    summary_table(R)
    fmt_table("Per vault and kind", {m: {k: v for k, v in R[m].items() if k[0] != "ALL"} for m in single})

    # choose BM25 variant and blink variant by overall nDCG
    bmkey = max(["bm25-pass", "bm25-pass-boost", "bm25-pass-boost+alias"], key=lambda m: R[m][("ALL", "all")]["ndcg"])
    emkey = max(["blink-prefix", "blink-noprefix"], key=lambda m: R[m][("ALL", "all")]["ndcg"])
    say(f"\nBlends use BM25 variant `{bmkey}` and embedding variant `{emkey}` (best overall nDCG@10 of each family).")

    grid = [("rrf", 60), ("rrf", 10)] + [(k, a) for k in ("minmax", "top", "maxpos") for a in (0.3, 0.5, 0.7)]
    BR = {}
    for kind, p in grid:
        key = f"{kind}-{p}"
        methods[key] = blend(bmkey, emkey, kind, p)
        BR[key] = evaluate(key)
    say("\n## Blends of BM25 passages + blink-8M (note level)\n")
    say("rrf-k: reciprocal rank fusion over top-100 passages of each. minmax-a: a*minmax(BM25)+(1-a)*minmax(cos) over union of top-100. "
        "top-a: a*BM25/top BM25 + (1-a)*raw cos. maxpos-a: a*BM25/(sum idf*(k1+1) over query terms) + (1-a)*raw cos.")
    summary_table(BR)
    best = max(BR, key=lambda m: (BR[m][("ALL", "all")]["ndcg"], BR[m][("ALL", "all")]["mrr"]))
    say(f"\nBest blend by overall nDCG@10: `{best}`")
    fmt_table(f"Best blend `{best}` per vault and kind", {best: {k: v for k, v in BR[best].items() if k[0] != "ALL"}})

    # ------------------------------------------------ arctic
    say("\n## snowflake-arctic-embed-xs\n")
    am = {}
    sub_note = None
    for name in NAMES:
        v, P, SECS, FM, rows, pnote, bms, ems, qe, pre = data[name]
        texts = pre if emkey == "blink-prefix" else [p["prose"] for p in P]
        # estimate throughput on a sample first
        if "arctic_est" not in tput:
            samp = texts[:: max(1, len(texts) // 400)][:400]
            m = arctic()
            t0 = time.time()
            m.encode(samp, batch_size=32, normalize_embeddings=True, show_progress_bar=False)
            tput["arctic_est"] = len(samp) / (time.time() - t0)
        # SUBSAMPLE: embed only passages that can reach the fused top 100: top SUBN of BM25 and of blink per query, plus labeled notes
        SUBN = 30
        keep = set()
        for qi, r in enumerate(rows):
            _, sb, _ = methods[bmkey][name][qi]
            _, se0, _ = methods[emkey][name][qi]
            keep.update(np.argsort(-sb)[:SUBN].tolist()); keep.update(np.argsort(-se0)[:SUBN].tolist())
            rel = {j["note"] for j in r["relevant"]}
            keep.update(i for i, n in enumerate(pnote) if n in rel)
        idx = np.array(sorted(keep))
        Es, tp = embed_arctic([texts[i] for i in idx], name + "_sub")
        E = np.zeros((len(texts), Es.shape[1]), dtype=Es.dtype)
        E[idx] = Es
        mask = np.zeros(len(texts), bool); mask[idx] = True
        say(f"arctic subsample {name}: embedded {len(idx)} of {len(P)} passages")
        if tp:
            tput.setdefault("arctic-xs", []).append((name, len(idx), tp))
        q = arctic().encode([r["query"] for r in rows], prompt_name="query", normalize_embeddings=True, show_progress_bar=False)
        am.setdefault("arctic", {})[name] = []
        for qi in range(len(rows)):
            s = np.where(mask, E @ q[qi], -1000.0)
            am["arctic"][name].append((note_rank_from_passages(np.where(mask, s + 1.0 + 1e-6, 0.0), pnote), s, None))
    methods["arctic"] = am["arctic"]
    bkind, bparam = best.rsplit("-", 1)
    bparam = float(bparam) if "." in bparam else int(bparam)
    methods[f"bm25+arctic {best}"] = blend(bmkey, "arctic", bkind, bparam)
    AR = {"arctic": evaluate("arctic"), f"bm25+arctic {best}": evaluate(f"bm25+arctic {best}"),
          f"bm25+blink {best}": BR[best]}
    # also arctic blends across the grid for sensitivity
    for kind, p in grid:
        key = f"A:{kind}-{p}"
        methods[key] = blend(bmkey, "arctic", kind, p)
        AR[key] = evaluate(key)
    summary_table({k: AR[k] for k in ["arctic", f"bm25+arctic {best}", f"bm25+blink {best}"]})
    fmt_table("arctic alone and blended, per vault and kind",
              {m: {k: v for k, v in AR[m].items() if k[0] != "ALL"} for m in ["arctic", f"bm25+arctic {best}"]})
    say("\n### Arctic blend parameter grid (overall)\n")
    summary_table({k: v for k, v in AR.items() if k.startswith("A:")})

    # ------------------------------------------------ passage-level
    say("\n## Passage-level hit@1 / hit@5 (queries with a `heading` label)\n")
    say("| method | n | hit@1 | hit@5 |")
    say("|---|---|---|---|")
    for m in single[1:] + [best, "arctic", f"bm25+arctic {best}"]:
        h1, h5, n = passage_hits(m)
        say(f"| {m} | {n} | {h1:.2f} | {h5:.2f} |")

    # ------------------------------------------------ throughput
    say("\n## Embedding throughput (this machine, CPU, %d cores)\n" % os.cpu_count())
    say("| model | vault | passages | passages/s |")
    say("|---|---|---|---|")
    for m in ("blink-8M", "arctic-xs"):
        for name, n, t in tput.get(m, []):
            say(f"| {m} | {name} | {n} | {t:.0f} |")
    if "arctic_est" in tput:
        say(f"| arctic-xs (400-passage sample, warm) | de-wiki | 400 | {tput['arctic_est']:.0f} |")

    # ------------------------------------------------ failures
    say(f"\n## Failure examples for best blend `{best}` (grade-2 note not at rank 1)\n")
    for name in NAMES:
        rows = data[name][4]
        say(f"\n### {name}\n")
        for i, r in enumerate(rows):
            ranked = methods[best][name][i][0]
            g2 = {j["note"] for j in r["relevant"] if j["grade"] == 2}
            rank = next((k for k, n in enumerate(ranked, 1) if n in g2), None)
            if rank == 1:
                continue
            above = ranked[: (rank - 1 if rank else 5)][:5]
            g = {j["note"]: j["grade"] for j in r["relevant"]}
            ab = ", ".join(f"{n}{' (g1)' if g.get(n) == 1 else ''}" for n in above)
            bm_rank = next((k for k, n in enumerate(methods[bmkey][name][i][0], 1) if n in g2), None)
            em_rank = next((k for k, n in enumerate(methods[emkey][name][i][0], 1) if n in g2), None)
            say(f"- `{r['id']}` [{r['kind']}] \"{r['query']}\" -> {sorted(g2)} at rank {rank or '>100-cand'} "
                f"(bm25 {bm_rank}, blink {em_rank}); above: {ab}")

    # ------------------------------------------------ tldr platform duplicates
    say("\n## tldr platform near-duplicates in the top 10\n")
    say("Per method: mean number of distinct command names (filename stems) among top-10 notes, and share of queries whose top 10 has a stem repeated across platforms.")
    say("| method | mean distinct stems in top 10 | queries with repeated stem |")
    say("|---|---|---|")
    for m in ["bm25-notes", bmkey, emkey, best, "arctic", f"bm25+arctic {best}"]:
        ds, rep = [], 0
        for i, r in enumerate(data["tldr"][4]):
            top = methods[m]["tldr"][i][0][:10]
            st = [Path(n).stem for n in top]
            ds.append(len(set(st)))
            rep += len(set(st)) < len(st)
        say(f"| {m} | {sum(ds)/len(ds):.1f} | {rep}/{len(ds)} |")
    say("\nExamples (best blend, top 10):")
    shown = 0
    for i, r in enumerate(data["tldr"][4]):
        top = methods[best]["tldr"][i][0][:10]
        st = Counter(Path(n).stem for n in top)
        dup = [s for s, c in st.items() if c > 1]
        if dup and shown < 6:
            shown += 1
            say(f"- `{r['id']}` \"{r['query']}\": " + ", ".join(top))

    (HERE / "results.md").write_text("\n".join(OUT) + "\n")


def summary_table(R):
    say("\n| method | ALL nDCG@10 | ALL MRR@10 | ALL R@1 | ALL R@10 | kw nDCG | para nDCG | no-ov nDCG | no-ov R@10 | de-wiki nDCG | blue-book nDCG | tldr nDCG |")
    say("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for m, r in R.items():
        a = r[("ALL", "all")]
        say(f"| {m} | {a['ndcg']:.3f} | {a['mrr']:.3f} | {a['r1']:.2f} | {a['r10']:.2f} | {r[('ALL','keyword')]['ndcg']:.2f} | "
            f"{r[('ALL','paraphrase')]['ndcg']:.2f} | {r[('ALL','no-overlap')]['ndcg']:.2f} | {r[('ALL','no-overlap')]['r10']:.2f} | "
            f"{r[('de-wiki','all')]['ndcg']:.2f} | {r[('blue-book','all')]['ndcg']:.2f} | {r[('tldr','all')]['ndcg']:.2f} |")


if __name__ == "__main__":
    main()
