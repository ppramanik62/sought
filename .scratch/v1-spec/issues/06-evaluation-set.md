# Evaluation set from public vaults

Type: task
Status: resolved

## Question

Assemble the evaluation set that ranking decisions are judged against: two or three public Markdown vaults with permissive licenses and different styles (heavy frontmatter, plain folders, few or no headings), all in English, plus 30 or more queries each with the notes that should rank first, including queries that share no words with their answer. Record where each vault comes from and its license.

## Answer

The set lives in [eval/](../eval/README.md). `fetch.sh` pulls three vaults at pinned commits, and `check.py` validates the labels and prints a BM25 baseline.

- Vaults: `de-wiki` ([data-engineering-wiki](https://github.com/data-engineering-community/data-engineering-wiki), CC0, 186 notes) is an Obsidian vault with frontmatter on 95% of notes, mixed-case keys, aliases, callouts and wikilinks. `blue-book` ([lyz-code/blue-book](https://github.com/lyz-code/blue-book) `docs/`, CC0, 1,122 notes, 1M words) has plain folders, long notes with many headings, and a newsletter folder of near-duplicate text. `tldr` ([tldr-pages](https://github.com/tldr-pages/tldr) `pages/`, CC-BY-4.0, 7,667 notes) has short notes with no frontmatter, one heading each, and heavy per-platform duplication.
- 105 queries (36 / 35 / 34), graded 2 (should rank first) or 1 (acceptable), with an optional answering heading for passage and answer-card checks. 31 are no-overlap queries, and `check.py` enforces that they share no content word with their answer's path, frontmatter, headings or answering text.
- BM25 baseline (R@10 on grade-2 notes): keyword 1.00 / 1.00 / 0.92, paraphrase 0.92 / 0.92 / 0.83, no-overlap 0.00 everywhere by construction.
- Gaps: one labeler. About 38 blue-book notes are mainly Spanish or Galician and stay in as noise. No candidate with heavier frontmatter had a clear license.
