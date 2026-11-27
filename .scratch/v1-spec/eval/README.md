# Evaluation set

The set that ranking decisions are judged against ([ticket 06](../issues/06-evaluation-set.md)): three public English Markdown vaults in different styles, pinned to commits, with 105 labeled queries.

```sh
./fetch.sh            # vaults into $XDG_CACHE_HOME/vault-search-eval (about 20 s, Markdown files only)
./check.py            # validate every query file and print the BM25 baseline
./check.py tldr "which process is listening on a port"   # BM25 top 10 for one query, for labeling
```

The vaults are never copied into this repo. `fetch.sh` does a depth-1, sparse, blob-less fetch of each pinned commit, keeping only `*.md` and skipping dot-folders.

## Vaults

| Name | Source | Commit | License | Vault root | Notes | Style |
|---|---|---|---|---|---|---|
| `de-wiki` | [data-engineering-community/data-engineering-wiki](https://github.com/data-engineering-community/data-engineering-wiki) | `db5b7a0` (2026-11-23) | CC0-1.0 | repo root | 186 | Obsidian vault with frontmatter, nested folders |
| `blue-book` | [lyz-code/blue-book](https://github.com/lyz-code/blue-book) | `e494de6` (2026-10-01) | CC0-1.0 | `docs/` | 1,122 | Plain folders, long notes with many headings, MkDocs |
| `tldr` | [tldr-pages/tldr](https://github.com/tldr-pages/tldr) | `875275a` (2026-11-26) | CC-BY-4.0 (pages) | `pages/` | 7,667 | Short notes, no frontmatter, one title heading |

These figures were measured at the pinned commits. Words exclude frontmatter and fenced code.

| | Frontmatter | Median keys | Median headings | Notes with no heading | Median words | Total words |
|---|---|---|---|---|---|---|
| `de-wiki` | 95% | 3 | 3 | 2% | 118 | 35k |
| `blue-book` | 34% | 3 | 7 | 4% | 278 | 1.02M |
| `tldr` | 0% | 0 | 1 | 0% | 70 | 557k |

What each vault stresses:

- `de-wiki` is a real Obsidian vault. It has `Aliases`, `Tags` and `publish` frontmatter whose key case varies (`Aliases` on 155 notes, `aliases` on 20). It also has wikilinks with display text, `![[embeds]]`, callouts, `^block-ids`, Mermaid blocks, an identical "wiki footer" boilerplate on 178 of 186 notes, and a few stub notes ("Brief description of the concept."). Aliases carry real search signal, such as `CDC` on Change Data Capture and `OBT` on One Big Table.
- `blue-book` is a personal wiki of 1M words in mostly flat folders. Its headings are often Markdown links (`# [Installation](https://…)`). It has a `newsletter/` folder of 486 changelog notes that repeat text from the topic notes, a realistic distractor. About 38 notes are mainly Spanish or Galician (for example `anticapacitismo`, `galego`). No query targets them. They stay as noise, the way a real vault would have them.
- `tldr` is 7.7k short notes with heavy near-duplication. The same command often exists per platform (`linux/top.md`, `osx/top.md`), and many tools overlap (`lsof`, `ss`, `netstat`). Each note is a single passage under the index design's heading rule. Only `pages/` (English) is fetched. The CC-BY-4.0 license requires attribution to the tldr-pages contributors if any of the text is ever redistributed.

Candidates rejected: `obsidianmd/obsidian-help` and `community-archive/obsidian-hub` have no license. `xy-241/CS-Notes` has heavy frontmatter, but its only license file is the MIT notice inherited from the Quartz template, which doesn't clearly cover the notes. `mdn/content` is CC-BY-SA, which is copyleft.

## Queries

There's one JSON Lines file per vault in `queries/`, and each line is one query:

```json
{"id": "bb-13", "kind": "paraphrase", "query": "how does caffeine affect sleep",
 "relevant": [{"note": "sleep.md", "grade": 2, "heading": "Caffeine"}]}
```

- `note` is the path relative to the vault root.
- `grade` 2 means the note should rank first, and when there are several grade-2 notes any of them is a correct top result. Grade 1 means acceptable in the top results but not the best answer.
- `heading` is optional. It names the section that answers the query, for judging passage results and the answer card. When it is missing, the whole note is the answer. The text is matched after stripping link syntax, so `# [Installation](https://…)` matches `"Installation"`.
- `kind` is one of three values.
  - `keyword` uses the note's own terms.
  - `paraphrase` is how a person would ask. Some word overlap is allowed.
  - `no-overlap` shares no content word with the grade-2 answer. `check.py` enforces this. It compares the query against the note's path, frontmatter, every heading, and the answering section (or the whole body if no heading is given), after lowercasing, removing stopwords and light stemming.

| | keyword | paraphrase | no-overlap | Total |
|---|---|---|---|---|
| `de-wiki` | 12 | 13 | 11 | 36 |
| `blue-book` | 12 | 13 | 10 | 35 |
| `tldr` | 12 | 12 | 10 | 34 |

`check.py` fails if a vault has fewer than 30 queries or fewer than 8 no-overlap queries, if a note or heading doesn't exist at the pinned commit, if a query has no grade-2 note, or if a no-overlap query shares a word with its answer.

## BM25 baseline

This is plain BM25 (k1 1.2, b 0.75) over whole notes, with the path included as text. It counts a hit only for a grade-2 note. It gives ranking ([ticket 08](../issues/08-ranking.md)) a floor to beat, and it shows that the query kinds separate as intended.

| | kind | R@1 | R@10 | MRR@10 |
|---|---|---|---|---|
| `de-wiki` | keyword | 1.00 | 1.00 | 1.00 |
| | paraphrase | 0.62 | 0.92 | 0.74 |
| | no-overlap | 0.00 | 0.00 | 0.00 |
| `blue-book` | keyword | 1.00 | 1.00 | 1.00 |
| | paraphrase | 0.62 | 0.92 | 0.74 |
| | no-overlap | 0.00 | 0.00 | 0.00 |
| `tldr` | keyword | 0.75 | 0.92 | 0.82 |
| | paraphrase | 0.50 | 0.83 | 0.61 |
| | no-overlap | 0.00 | 0.00 | 0.00 |

The 0.00 on no-overlap holds by construction, because pure word search can't find those notes. That row measures what meaning search adds. The `tldr` keyword misses are real BM25 failures on a large, overlapping vault. For example, "tar extract archive" ranks `atool` and `engrampa` above `tar`.

## Caveats

- One person labeled the set. Labels were checked against the BM25 top 10 for every keyword and paraphrase query, and plausible neighbors were added as grade 1, but a second labeler would catch more.
- The no-overlap rule uses a crude stemmer. It catches `archive`/`archived`, but not every morphological pair.
- `check.py` is planning tooling in Python, like the other throwaway scripts under `.scratch/`. The app's evaluation harness should read the same JSONL files from Rust.
