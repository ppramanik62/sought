# Ranking and why-it-matched

Type: grilling
Status: resolved
Blocked by: 06, 07

## Question

How are word results and meaning results blended into one ranking, and how is each result's word and meaning contribution computed for the why-it-matched marks? Decide the blend, how frontmatter, titles and headings are weighted, how the answer card picks its passages, and the score on the evaluation set that v1 must reach.

## Answer

Resolved by grilling with the user on 2026-11-26. Measurements: [ranking-experiment.md](../research/ranking-experiment.md), produced by [eval/rank_exp.py](../eval/rank_exp.py) (Python, throwaway; it needs `model2vec` and `sentence-transformers`).

1. **Result unit.** One row per note, scored by its best passage, with "+N more in this note" expanding the rest. Same-titled notes are not folded in v1; tldr's platform crowding (`linux/x`, `osx/x`, `common/x`) is a known cost.
2. **Candidates.** A word side and a meaning side each return their top 100 passages. Word side: BM25 over passages. Each passage is indexed with its note title, folder path and heading path as extra fields. Meaning side: blink-8M embeddings of "title > heading path" plus a blank line plus the passage text. The prefix matters: without it blink loses 0.055 nDCG@10 (0.601 to 0.546).
3. **Field weights.** Title x3, folder path x2, heading path as part of the path field, aliases x3, body x1. Fixed defaults, not a setting. They beat unweighted passages by 0.022 nDCG@10 (0.574 to 0.596) and bring blue-book keyword R@1 from 0.67 back to 1.00. Frontmatter keys named alias, aliases or title (any case) feed the title field and tags feed the heading field. Every other key is filter-only.
4. **Blend.** Reciprocal rank fusion, score 1/(10 + rank) from each side, summed. No score normalization and no weight to tune. Score mixing was no better: all 11 settings tried fell between 0.600 and 0.616 nDCG@10, against 0.620 for rank fusion with k=10 and 0.611 with k=60.
5. **Typing.** Meaning search embeds only completed words. The last word joins after a space or about 300 ms without typing. A one-word query is word-only until then.
6. **Why-it-matched marks.** Matched terms are highlighted, with stem and typo matches styled differently from exact ones. A two-part bar shows the word and meaning share of the fused score. The passage sentences most similar to the query (static model, per sentence) are highlighted in a separate style.
7. **Answer card.** The 1 to 3 sentences most similar to the query, taken from the top 3 passages and at most 2 notes, each linking to its note and heading. It shows only when the top result has a word match and its best sentence clears a similarity threshold. The threshold is set at implementation time by measurement: the card must appear for at least half of the queries that have a `heading` label and be right when it does. Only 7 queries have a `heading` today, so the plan includes labeling more.
8. **Transformer preset.** Not in v1. snowflake-arctic-embed-xs, blended the same way, reached 0.636 nDCG@10 against 0.620, and no-overlap R@10 of 0.32 against 0.13. That is a gain of about 6 no-overlap queries out of 31 and a gain inside the noise of a 105-query set tuned on itself. It runs at about 20 to 24 passages per second on 16 CPU cores, which is minutes per large vault, and needs ONNX Runtime. Its numbers cover a rerank of a subsample (3,350 of 18.9k passages, top 30 of each side plus labeled notes). Post-v1, a transformer preset has to beat static plus words on the evaluation set by a clear margin on no-overlap and paraphrase queries.
9. **Tuning.** Leave-one-vault-out. Rank fusion with k=10 was the best setting in all three folds, so the held-out scores equal those below.

**v1 target**, on held-out scores:

| Measure | Required | Measured now |
|---|---|---|
| Overall nDCG@10 | above BM25 over whole notes (0.600) | 0.620 |
| Keyword R@10 | 1.00 in de-wiki and blue-book, no worse than BM25 in tldr | 1.00, 1.00, 1.00 |
| Keyword nDCG@10 | within 0.05 of BM25 over whole notes, per vault | 0.98, 0.95, 0.88 against 1.00, 0.99, 0.86 |
| No-overlap R@10 | at least 0.10 overall | 0.13 |

Keyword R@1 is not gated. The blend loses one keyword query to rank 2 in de-wiki (`de-01`, behind a grade-1 neighbor) and in blue-book (`bb-11`, behind two newsletter changelog notes), and 12 queries per kind is too few for R@1 to be a gate.

Gaps to watch: tldr paraphrase R@1 is 0.50 and the near-duplicate platform notes crowd results; no-overlap queries that are short or metaphorical ("who is hogging the cpu", "buy a bigger machine") are missed by both models; and the blend's no-overlap recall (0.13) is well below meaning search alone (0.26), because fusion pushes meaning-only hits below word matches. The answer card and why-marks are where meaning-only hits are meant to surface; if post-v1 testing shows they are lost, revisit slot reservation.
