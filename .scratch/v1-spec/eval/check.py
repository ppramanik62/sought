#!/usr/bin/env python3
"""Validates the evaluation queries against the fetched vaults and reports a BM25 baseline.

Usage:
  check.py [--vaults DIR]                 validate every queries/*.jsonl and print the baseline
  check.py [--vaults DIR] VAULT "query"   print the BM25 top 10 for one query (for labeling)
"""
import argparse, json, math, os, re, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOTS = {"de-wiki": "", "blue-book": "docs", "tldr": "pages"}
MIN_QUERIES, MIN_NO_OVERLAP = 30, 8
KINDS = {"keyword", "paraphrase", "no-overlap"}

STOP = set("""a about above after again all am an and any are as at be been before being below between both but by
can could did do does doing down during each few for from further had has have having he her here hers him his how i
if in into is it its itself just me more most my no nor not now of off on once only or other our out over own same she
should so some such than that the their them then there these they this those through to too under until up very was
we were what when where which while who whom why will with would you your yours i'm it's can't don't""".split())


def stem(w):
    w = _strip(w)
    return w[:-1] if w.endswith("e") and len(w) > 3 else w


def _strip(w):
    for suf, rep in (("ies", "y"), ("sses", "ss"), ("ing", ""), ("ed", ""), ("es", ""), ("s", "")):
        if w.endswith(suf) and len(w) - len(suf) >= 3:
            return w[: len(w) - len(suf)] + rep
    return w


def terms(text):
    return [stem(w) for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP]


def split_frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return (m.group(1), text[m.end():]) if m else ("", text)


def section(body, heading):
    """Text under the first heading whose text equals `heading`, up to the next heading of the same or higher level."""
    lines, out, level = body.split("\n"), None, 0
    for line in lines:
        m = re.match(r"(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if m and out is not None and len(m.group(1)) <= level:
            break
        if m and out is None and re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(2)).strip() == heading:
            out, level = [], len(m.group(1))
            continue
        if out is not None:
            out.append(line)
    return None if out is None else "\n".join(out)


class Vault:
    def __init__(self, root):
        self.root = root
        self.notes = {}
        for p in sorted(root.rglob("*.md")):
            rel = p.relative_to(root).as_posix()
            if any(part.startswith(".") for part in rel.split("/")):
                continue
            self.notes[rel] = p.read_text(errors="replace")
        self.tf = {n: Counter(terms(n[:-3].replace("/", " ") + "\n" + t)) for n, t in self.notes.items()}
        self.len = {n: sum(c.values()) for n, c in self.tf.items()}
        self.avg = sum(self.len.values()) / len(self.len)
        df = Counter(t for c in self.tf.values() for t in c)
        self.idf = {t: math.log(1 + (len(self.tf) - d + 0.5) / (d + 0.5)) for t, d in df.items()}

    def bm25(self, query, k1=1.2, b=0.75):
        q = set(terms(query))
        scores = {}
        for n, c in self.tf.items():
            s = sum(self.idf[t] * c[t] * (k1 + 1) / (c[t] + k1 * (1 - b + b * self.len[n] / self.avg)) for t in q if t in c)
            if s:
                scores[n] = s
        return sorted(scores, key=scores.get, reverse=True)

    def answer_text(self, note, heading):
        """Title, folders, frontmatter, every heading, and the answering passage (or whole body without a heading)."""
        fm, body = split_frontmatter(self.notes[note])
        heads = " ".join(re.findall(r"^#{1,6}\s+(.*)$", body, re.M))
        passage = body if heading is None else section(body, heading)
        return None if passage is None else " ".join([note[:-3].replace("/", " "), fm, heads, passage])


def load(path):
    rows = []
    for i, line in enumerate(path.read_text().splitlines(), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as e:
                sys.exit(f"{path.name}:{i}: {e}")
    return rows


def validate(name, vault, rows):
    errors, ids = [], set()
    for r in rows:
        where = f"{name}/{r.get('id')}"
        if r.get("id") in ids:
            errors.append(f"{where}: duplicate id")
        ids.add(r.get("id"))
        if r.get("kind") not in KINDS:
            errors.append(f"{where}: kind must be one of {sorted(KINDS)}")
        rel = r.get("relevant") or []
        if not any(j.get("grade") == 2 for j in rel):
            errors.append(f"{where}: needs at least one grade-2 note")
        for j in rel:
            if j.get("note") not in vault.notes:
                errors.append(f"{where}: no note {j.get('note')!r}")
                continue
            if j.get("grade") not in (1, 2):
                errors.append(f"{where}: grade must be 1 or 2")
            text = vault.answer_text(j["note"], j.get("heading"))
            if text is None:
                errors.append(f"{where}: no heading {j.get('heading')!r} in {j['note']}")
            elif r.get("kind") == "no-overlap" and j.get("grade") == 2:
                shared = set(terms(r["query"])) & set(terms(text))
                if shared:
                    errors.append(f"{where}: no-overlap query shares {sorted(shared)} with {j['note']}")
    if len(rows) < MIN_QUERIES:
        errors.append(f"{name}: {len(rows)} queries, need {MIN_QUERIES}")
    n_no = sum(r.get("kind") == "no-overlap" for r in rows)
    if n_no < MIN_NO_OVERLAP:
        errors.append(f"{name}: {n_no} no-overlap queries, need {MIN_NO_OVERLAP}")
    return errors


def baseline(vault, rows):
    by_kind = {}
    for r in rows:
        ranked = vault.bm25(r["query"])[:10]
        best = {j["note"] for j in r["relevant"] if j["grade"] == 2}
        rank = next((i for i, n in enumerate(ranked, 1) if n in best), None)
        by_kind.setdefault(r["kind"], []).append(rank)
    return by_kind


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vaults", type=Path, default=Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "vault-search-eval")
    ap.add_argument("vault", nargs="?")
    ap.add_argument("query", nargs="?")
    a = ap.parse_args()

    if a.vault:
        v = Vault(a.vaults / a.vault / ROOTS[a.vault])
        for i, n in enumerate(v.bm25(a.query)[:10], 1):
            print(f"{i:2} {n}")
        return

    failed = False
    print(f"{'vault':10} {'kind':11} {'n':>3} {'R@1':>5} {'R@10':>5} {'MRR@10':>7}   (BM25 over whole notes, grade-2 hits)")
    for qf in sorted((HERE / "queries").glob("*.jsonl")):
        name = qf.stem
        v = Vault(a.vaults / name / ROOTS[name])
        rows = load(qf)
        errs = validate(name, v, rows)
        for e in errs:
            print("ERROR", e, file=sys.stderr)
        failed |= bool(errs)
        if errs:
            continue
        for kind, ranks in sorted(baseline(v, rows).items()):
            n = len(ranks)
            r1 = sum(r == 1 for r in ranks) / n
            r10 = sum(r is not None for r in ranks) / n
            mrr = sum(1 / r for r in ranks if r) / n
            print(f"{name:10} {kind:11} {n:3} {r1:5.2f} {r10:5.2f} {mrr:7.2f}")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
