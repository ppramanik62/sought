# Ranking experiment results

## Passage counts

| vault | notes | passages | median prose words/passage | passages with no prose (code only) |
|---|---|---|---|---|
| de-wiki | 186 | 590 | 84 | 0 |
| blue-book | 1122 | 10556 | 93 | 79 |
| tldr | 7667 | 7758 | 77 | 0 |

## Single methods (note level)

Note score = best passage score. R@1/R@10/MRR@10 count grade-2 notes only; nDCG@10 uses gain = grade (2 or 1), log2 discount, ideal from labels.

| method | ALL nDCG@10 | ALL MRR@10 | ALL R@1 | ALL R@10 | kw nDCG | para nDCG | no-ov nDCG | no-ov R@10 | de-wiki nDCG | blue-book nDCG | tldr nDCG |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bm25-notes | 0.600 | 0.574 | 0.52 | 0.66 | 0.95 | 0.74 | 0.02 | 0.00 | 0.64 | 0.64 | 0.51 |
| bm25-pass | 0.574 | 0.544 | 0.49 | 0.66 | 0.89 | 0.73 | 0.02 | 0.00 | 0.64 | 0.57 | 0.51 |
| bm25-pass-boost | 0.596 | 0.580 | 0.54 | 0.65 | 0.95 | 0.73 | 0.02 | 0.00 | 0.65 | 0.61 | 0.52 |
| bm25-pass-boost+alias | 0.596 | 0.577 | 0.53 | 0.66 | 0.95 | 0.73 | 0.02 | 0.00 | 0.65 | 0.61 | 0.52 |
| blink-prefix | 0.601 | 0.550 | 0.47 | 0.75 | 0.93 | 0.69 | 0.11 | 0.26 | 0.68 | 0.63 | 0.49 |
| blink-noprefix | 0.546 | 0.481 | 0.37 | 0.71 | 0.79 | 0.67 | 0.10 | 0.19 | 0.66 | 0.53 | 0.44 |

### Per vault and kind

| method | vault | kind | n | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---|---|---|---|---|---|---|
| bm25-notes | de-wiki | keyword | 12 | 1.00 | 1.00 | 1.00 | 1.00 |
| bm25-notes | de-wiki | paraphrase | 13 | 0.62 | 0.92 | 0.74 | 0.82 |
| bm25-notes | de-wiki | no-overlap | 11 | 0.00 | 0.00 | 0.00 | 0.05 |
| bm25-notes | de-wiki | all | 36 | 0.56 | 0.67 | 0.60 | 0.64 |
| bm25-notes | blue-book | keyword | 12 | 1.00 | 1.00 | 1.00 | 1.00 |
| bm25-notes | blue-book | paraphrase | 13 | 0.62 | 0.92 | 0.74 | 0.80 |
| bm25-notes | blue-book | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| bm25-notes | blue-book | all | 35 | 0.57 | 0.69 | 0.62 | 0.64 |
| bm25-notes | tldr | keyword | 12 | 0.75 | 0.92 | 0.82 | 0.86 |
| bm25-notes | tldr | paraphrase | 12 | 0.50 | 0.83 | 0.61 | 0.59 |
| bm25-notes | tldr | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| bm25-notes | tldr | all | 34 | 0.44 | 0.62 | 0.50 | 0.51 |
| bm25-pass | de-wiki | keyword | 12 | 0.92 | 1.00 | 0.96 | 0.98 |
| bm25-pass | de-wiki | paraphrase | 13 | 0.69 | 0.92 | 0.77 | 0.82 |
| bm25-pass | de-wiki | no-overlap | 11 | 0.00 | 0.00 | 0.00 | 0.05 |
| bm25-pass | de-wiki | all | 36 | 0.56 | 0.67 | 0.60 | 0.64 |
| bm25-pass | blue-book | keyword | 12 | 0.67 | 1.00 | 0.77 | 0.83 |
| bm25-pass | blue-book | paraphrase | 13 | 0.62 | 0.92 | 0.71 | 0.76 |
| bm25-pass | blue-book | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| bm25-pass | blue-book | all | 35 | 0.46 | 0.69 | 0.53 | 0.57 |
| bm25-pass | tldr | keyword | 12 | 0.75 | 0.92 | 0.82 | 0.86 |
| bm25-pass | tldr | paraphrase | 12 | 0.50 | 0.83 | 0.61 | 0.59 |
| bm25-pass | tldr | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| bm25-pass | tldr | all | 34 | 0.44 | 0.62 | 0.50 | 0.51 |
| bm25-pass-boost | de-wiki | keyword | 12 | 0.92 | 1.00 | 0.96 | 0.98 |
| bm25-pass-boost | de-wiki | paraphrase | 13 | 0.77 | 0.92 | 0.81 | 0.85 |
| bm25-pass-boost | de-wiki | no-overlap | 11 | 0.00 | 0.00 | 0.00 | 0.05 |
| bm25-pass-boost | de-wiki | all | 36 | 0.58 | 0.67 | 0.61 | 0.65 |
| bm25-pass-boost | blue-book | keyword | 12 | 1.00 | 1.00 | 1.00 | 0.99 |
| bm25-pass-boost | blue-book | paraphrase | 13 | 0.62 | 0.85 | 0.70 | 0.73 |
| bm25-pass-boost | blue-book | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| bm25-pass-boost | blue-book | all | 35 | 0.57 | 0.66 | 0.60 | 0.61 |
| bm25-pass-boost | tldr | keyword | 12 | 0.83 | 0.92 | 0.88 | 0.89 |
| bm25-pass-boost | tldr | paraphrase | 12 | 0.50 | 0.83 | 0.61 | 0.60 |
| bm25-pass-boost | tldr | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| bm25-pass-boost | tldr | all | 34 | 0.47 | 0.62 | 0.52 | 0.52 |
| bm25-pass-boost+alias | de-wiki | keyword | 12 | 0.92 | 1.00 | 0.96 | 0.98 |
| bm25-pass-boost+alias | de-wiki | paraphrase | 13 | 0.69 | 1.00 | 0.79 | 0.85 |
| bm25-pass-boost+alias | de-wiki | no-overlap | 11 | 0.00 | 0.00 | 0.00 | 0.05 |
| bm25-pass-boost+alias | de-wiki | all | 36 | 0.56 | 0.69 | 0.60 | 0.65 |
| bm25-pass-boost+alias | blue-book | keyword | 12 | 1.00 | 1.00 | 1.00 | 0.99 |
| bm25-pass-boost+alias | blue-book | paraphrase | 13 | 0.62 | 0.85 | 0.70 | 0.73 |
| bm25-pass-boost+alias | blue-book | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| bm25-pass-boost+alias | blue-book | all | 35 | 0.57 | 0.66 | 0.60 | 0.61 |
| bm25-pass-boost+alias | tldr | keyword | 12 | 0.83 | 0.92 | 0.88 | 0.89 |
| bm25-pass-boost+alias | tldr | paraphrase | 12 | 0.50 | 0.83 | 0.61 | 0.60 |
| bm25-pass-boost+alias | tldr | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| bm25-pass-boost+alias | tldr | all | 34 | 0.47 | 0.62 | 0.52 | 0.52 |
| blink-prefix | de-wiki | keyword | 12 | 0.92 | 1.00 | 0.96 | 0.98 |
| blink-prefix | de-wiki | paraphrase | 13 | 0.54 | 0.85 | 0.66 | 0.76 |
| blink-prefix | de-wiki | no-overlap | 11 | 0.00 | 0.55 | 0.12 | 0.24 |
| blink-prefix | de-wiki | all | 36 | 0.50 | 0.81 | 0.60 | 0.68 |
| blink-prefix | blue-book | keyword | 12 | 0.92 | 1.00 | 0.94 | 0.94 |
| blink-prefix | blue-book | paraphrase | 13 | 0.62 | 1.00 | 0.73 | 0.77 |
| blink-prefix | blue-book | no-overlap | 10 | 0.00 | 0.20 | 0.06 | 0.08 |
| blink-prefix | blue-book | all | 35 | 0.54 | 0.77 | 0.61 | 0.63 |
| blink-prefix | tldr | keyword | 12 | 0.75 | 1.00 | 0.82 | 0.86 |
| blink-prefix | tldr | paraphrase | 12 | 0.25 | 0.92 | 0.42 | 0.51 |
| blink-prefix | tldr | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| blink-prefix | tldr | all | 34 | 0.35 | 0.68 | 0.44 | 0.49 |
| blink-noprefix | de-wiki | keyword | 12 | 0.83 | 1.00 | 0.90 | 0.94 |
| blink-noprefix | de-wiki | paraphrase | 13 | 0.54 | 0.85 | 0.67 | 0.75 |
| blink-noprefix | de-wiki | no-overlap | 11 | 0.00 | 0.45 | 0.14 | 0.24 |
| blink-noprefix | de-wiki | all | 36 | 0.47 | 0.78 | 0.58 | 0.66 |
| blink-noprefix | blue-book | keyword | 12 | 0.50 | 0.92 | 0.61 | 0.69 |
| blink-noprefix | blue-book | paraphrase | 13 | 0.54 | 1.00 | 0.65 | 0.75 |
| blink-noprefix | blue-book | no-overlap | 10 | 0.00 | 0.10 | 0.05 | 0.06 |
| blink-noprefix | blue-book | all | 35 | 0.37 | 0.71 | 0.47 | 0.53 |
| blink-noprefix | tldr | keyword | 12 | 0.50 | 1.00 | 0.67 | 0.75 |
| blink-noprefix | tldr | paraphrase | 12 | 0.25 | 0.83 | 0.42 | 0.50 |
| blink-noprefix | tldr | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| blink-noprefix | tldr | all | 34 | 0.26 | 0.65 | 0.38 | 0.44 |

Blends use BM25 variant `bm25-pass-boost+alias` and embedding variant `blink-prefix` (best overall nDCG@10 of each family).

## Blends of BM25 passages + blink-8M (note level)

rrf-k: reciprocal rank fusion over top-100 passages of each. minmax-a: a*minmax(BM25)+(1-a)*minmax(cos) over union of top-100. top-a: a*BM25/top BM25 + (1-a)*raw cos. maxpos-a: a*BM25/(sum idf*(k1+1) over query terms) + (1-a)*raw cos.

| method | ALL nDCG@10 | ALL MRR@10 | ALL R@1 | ALL R@10 | kw nDCG | para nDCG | no-ov nDCG | no-ov R@10 | de-wiki nDCG | blue-book nDCG | tldr nDCG |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rrf-60 | 0.611 | 0.575 | 0.50 | 0.70 | 0.94 | 0.76 | 0.05 | 0.06 | 0.64 | 0.64 | 0.55 |
| rrf-10 | 0.620 | 0.581 | 0.50 | 0.72 | 0.94 | 0.77 | 0.07 | 0.13 | 0.66 | 0.64 | 0.56 |
| minmax-0.3 | 0.606 | 0.559 | 0.48 | 0.72 | 0.92 | 0.75 | 0.07 | 0.13 | 0.66 | 0.62 | 0.53 |
| minmax-0.5 | 0.606 | 0.568 | 0.50 | 0.70 | 0.93 | 0.77 | 0.03 | 0.03 | 0.66 | 0.61 | 0.55 |
| minmax-0.7 | 0.613 | 0.581 | 0.51 | 0.70 | 0.97 | 0.75 | 0.03 | 0.03 | 0.66 | 0.63 | 0.55 |
| top-0.3 | 0.600 | 0.558 | 0.48 | 0.70 | 0.92 | 0.77 | 0.03 | 0.03 | 0.65 | 0.61 | 0.53 |
| top-0.5 | 0.606 | 0.571 | 0.50 | 0.70 | 0.95 | 0.75 | 0.03 | 0.03 | 0.66 | 0.62 | 0.54 |
| top-0.7 | 0.613 | 0.584 | 0.53 | 0.70 | 0.97 | 0.75 | 0.03 | 0.03 | 0.65 | 0.63 | 0.55 |
| maxpos-0.3 | 0.607 | 0.559 | 0.47 | 0.73 | 0.92 | 0.74 | 0.08 | 0.16 | 0.67 | 0.62 | 0.53 |
| maxpos-0.5 | 0.611 | 0.574 | 0.50 | 0.71 | 0.93 | 0.76 | 0.05 | 0.10 | 0.66 | 0.62 | 0.55 |
| maxpos-0.7 | 0.616 | 0.582 | 0.51 | 0.70 | 0.97 | 0.76 | 0.03 | 0.03 | 0.65 | 0.64 | 0.55 |

Best blend by overall nDCG@10: `rrf-10`

### Best blend `rrf-10` per vault and kind

| method | vault | kind | n | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---|---|---|---|---|---|---|
| rrf-10 | de-wiki | keyword | 12 | 0.92 | 1.00 | 0.96 | 0.98 |
| rrf-10 | de-wiki | paraphrase | 13 | 0.62 | 0.92 | 0.71 | 0.80 |
| rrf-10 | de-wiki | no-overlap | 11 | 0.00 | 0.27 | 0.05 | 0.14 |
| rrf-10 | de-wiki | all | 36 | 0.53 | 0.75 | 0.59 | 0.66 |
| rrf-10 | blue-book | keyword | 12 | 0.92 | 1.00 | 0.94 | 0.95 |
| rrf-10 | blue-book | paraphrase | 13 | 0.62 | 1.00 | 0.75 | 0.81 |
| rrf-10 | blue-book | no-overlap | 10 | 0.00 | 0.10 | 0.03 | 0.05 |
| rrf-10 | blue-book | all | 35 | 0.54 | 0.74 | 0.61 | 0.64 |
| rrf-10 | tldr | keyword | 12 | 0.75 | 1.00 | 0.85 | 0.88 |
| rrf-10 | tldr | paraphrase | 12 | 0.50 | 0.92 | 0.68 | 0.70 |
| rrf-10 | tldr | no-overlap | 10 | 0.00 | 0.00 | 0.00 | 0.00 |
| rrf-10 | tldr | all | 34 | 0.44 | 0.68 | 0.54 | 0.56 |

## snowflake-arctic-embed-xs

arctic subsample de-wiki: embedded 508 of 590 passages
arctic subsample blue-book: embedded 1491 of 10556 passages
arctic subsample tldr: embedded 1349 of 7758 passages

| method | ALL nDCG@10 | ALL MRR@10 | ALL R@1 | ALL R@10 | kw nDCG | para nDCG | no-ov nDCG | no-ov R@10 | de-wiki nDCG | blue-book nDCG | tldr nDCG |
|---|---|---|---|---|---|---|---|---|---|---|---|
| arctic | 0.640 | 0.602 | 0.52 | 0.76 | 0.92 | 0.68 | 0.26 | 0.35 | 0.71 | 0.71 | 0.49 |
| bm25+arctic rrf-10 | 0.636 | 0.600 | 0.52 | 0.79 | 0.94 | 0.76 | 0.13 | 0.32 | 0.70 | 0.66 | 0.54 |
| bm25+blink rrf-10 | 0.620 | 0.581 | 0.50 | 0.72 | 0.94 | 0.77 | 0.07 | 0.13 | 0.66 | 0.64 | 0.56 |

### arctic alone and blended, per vault and kind

| method | vault | kind | n | R@1 | R@10 | MRR@10 | nDCG@10 |
|---|---|---|---|---|---|---|---|
| arctic | de-wiki | keyword | 12 | 1.00 | 1.00 | 1.00 | 0.97 |
| arctic | de-wiki | paraphrase | 13 | 0.62 | 0.92 | 0.74 | 0.76 |
| arctic | de-wiki | no-overlap | 11 | 0.27 | 0.45 | 0.33 | 0.37 |
| arctic | de-wiki | all | 36 | 0.64 | 0.81 | 0.70 | 0.71 |
| arctic | blue-book | keyword | 12 | 0.92 | 1.00 | 0.94 | 0.95 |
| arctic | blue-book | paraphrase | 13 | 0.69 | 1.00 | 0.80 | 0.86 |
| arctic | blue-book | no-overlap | 10 | 0.10 | 0.40 | 0.16 | 0.23 |
| arctic | blue-book | all | 35 | 0.60 | 0.83 | 0.66 | 0.71 |
| arctic | tldr | keyword | 12 | 0.75 | 0.92 | 0.81 | 0.83 |
| arctic | tldr | paraphrase | 12 | 0.08 | 0.75 | 0.30 | 0.42 |
| arctic | tldr | no-overlap | 10 | 0.10 | 0.20 | 0.15 | 0.18 |
| arctic | tldr | all | 34 | 0.32 | 0.65 | 0.43 | 0.49 |
| bm25+arctic rrf-10 | de-wiki | keyword | 12 | 1.00 | 1.00 | 1.00 | 0.99 |
| bm25+arctic rrf-10 | de-wiki | paraphrase | 13 | 0.77 | 1.00 | 0.84 | 0.87 |
| bm25+arctic rrf-10 | de-wiki | no-overlap | 11 | 0.00 | 0.45 | 0.10 | 0.20 |
| bm25+arctic rrf-10 | de-wiki | all | 36 | 0.61 | 0.83 | 0.67 | 0.70 |
| bm25+arctic rrf-10 | blue-book | keyword | 12 | 0.92 | 1.00 | 0.96 | 0.96 |
| bm25+arctic rrf-10 | blue-book | paraphrase | 13 | 0.62 | 1.00 | 0.75 | 0.80 |
| bm25+arctic rrf-10 | blue-book | no-overlap | 10 | 0.00 | 0.30 | 0.08 | 0.13 |
| bm25+arctic rrf-10 | blue-book | all | 35 | 0.54 | 0.80 | 0.63 | 0.66 |
| bm25+arctic rrf-10 | tldr | keyword | 12 | 0.75 | 1.00 | 0.83 | 0.87 |
| bm25+arctic rrf-10 | tldr | paraphrase | 12 | 0.42 | 0.92 | 0.55 | 0.59 |
| bm25+arctic rrf-10 | tldr | no-overlap | 10 | 0.00 | 0.20 | 0.04 | 0.07 |
| bm25+arctic rrf-10 | tldr | all | 34 | 0.41 | 0.74 | 0.50 | 0.54 |

### Arctic blend parameter grid (overall)


| method | ALL nDCG@10 | ALL MRR@10 | ALL R@1 | ALL R@10 | kw nDCG | para nDCG | no-ov nDCG | no-ov R@10 | de-wiki nDCG | blue-book nDCG | tldr nDCG |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A:rrf-60 | 0.615 | 0.583 | 0.52 | 0.74 | 0.94 | 0.76 | 0.06 | 0.16 | 0.68 | 0.64 | 0.52 |
| A:rrf-10 | 0.636 | 0.600 | 0.52 | 0.79 | 0.94 | 0.76 | 0.13 | 0.32 | 0.70 | 0.66 | 0.54 |
| A:minmax-0.3 | 0.612 | 0.585 | 0.52 | 0.70 | 0.94 | 0.74 | 0.07 | 0.16 | 0.69 | 0.61 | 0.52 |
| A:minmax-0.5 | 0.605 | 0.583 | 0.53 | 0.68 | 0.95 | 0.74 | 0.03 | 0.06 | 0.67 | 0.61 | 0.53 |
| A:minmax-0.7 | 0.596 | 0.574 | 0.52 | 0.66 | 0.95 | 0.73 | 0.02 | 0.00 | 0.65 | 0.61 | 0.52 |
| A:top-0.3 | 0.613 | 0.588 | 0.53 | 0.70 | 0.96 | 0.77 | 0.02 | 0.00 | 0.66 | 0.64 | 0.54 |
| A:top-0.5 | 0.600 | 0.570 | 0.51 | 0.69 | 0.96 | 0.73 | 0.02 | 0.00 | 0.65 | 0.61 | 0.54 |
| A:top-0.7 | 0.606 | 0.589 | 0.55 | 0.68 | 0.96 | 0.75 | 0.02 | 0.00 | 0.65 | 0.62 | 0.54 |
| A:maxpos-0.3 | 0.641 | 0.615 | 0.55 | 0.75 | 0.95 | 0.79 | 0.10 | 0.19 | 0.71 | 0.67 | 0.54 |
| A:maxpos-0.5 | 0.614 | 0.585 | 0.52 | 0.71 | 0.96 | 0.76 | 0.03 | 0.06 | 0.68 | 0.63 | 0.53 |
| A:maxpos-0.7 | 0.604 | 0.577 | 0.52 | 0.69 | 0.96 | 0.74 | 0.02 | 0.00 | 0.65 | 0.61 | 0.55 |

## Passage-level hit@1 / hit@5 (queries with a `heading` label)

| method | n | hit@1 | hit@5 |
|---|---|---|---|
| bm25-pass | 7 | 0.29 | 0.43 |
| bm25-pass-boost | 7 | 0.43 | 0.43 |
| bm25-pass-boost+alias | 7 | 0.43 | 0.43 |
| blink-prefix | 7 | 0.14 | 0.43 |
| blink-noprefix | 7 | 0.14 | 0.29 |
| rrf-10 | 7 | 0.29 | 0.43 |
| arctic | 7 | 0.14 | 0.29 |
| bm25+arctic rrf-10 | 7 | 0.29 | 0.43 |

## Embedding throughput (this machine, CPU, 16 cores)

| model | vault | passages | passages/s |
|---|---|---|---|
| arctic-xs | de-wiki | 508 | 24 |
| arctic-xs | blue-book | 1491 | 23 |
| arctic-xs | tldr | 1349 | 19 |
| arctic-xs (400-passage sample, warm) | de-wiki | 400 | 21 |

## Failure examples for best blend `rrf-10` (grade-2 note not at rank 1)


### de-wiki

- `de-01` [keyword] "change data capture transaction log" -> ['Concepts/Data Ingestion/Change Data Capture.md'] at rank 2 (bm25 2, blink 2); above: Tools/Data Ingestion/Debezium.md (g1)
- `de-14` [paraphrase] "delete the destination table and reload all of it every time" -> ['Concepts/Data Ingestion/Full Load.md'] at rank 3 (bm25 5, blink 4); above: Guides/SQL Guide.md, Concepts/Data Modeling/Normalization.md
- `de-16` [paraphrase] "free public data to practice on" -> ['FAQ/Where can I find datasets to practice with.md'] at rank 18 (bm25 5, blink 71); above: Concepts/Concepts.md, Guides/Data Pipeline Best Practices.md, Guides/Data Governance Guide.md, Concepts/Software Engineering/Data Unit Test.md, Concepts/Data Pipeline.md
- `de-17` [paraphrase] "unit tests for data quality on Spark" -> ['Tools/Data Quality/Deequ.md'] at rank 8 (bm25 3, blink 47); above: Concepts/Software Engineering/Data Unit Test.md (g1), Guides/Testing Your Data Pipeline.md (g1), Guides/Data Pipeline Best Practices.md, Tools/Data Processing/Apache Spark.md, Tools/Data Processing/dbt.md
- `de-19` [paraphrase] "combine a batch layer with a streaming speed layer" -> ['Concepts/Data Architecture/Lambda Architecture.md'] at rank 3 (bm25 1, blink 3); above: Concepts/Data Architecture/Kappa Architecture.md (g1), Concepts/Data Processing/Batch Data Processing.md
- `de-25` [paraphrase] "stream inserts, updates and deletes from a database into Kafka" -> ['Tools/Data Ingestion/Debezium.md'] at rank 2 (bm25 1, blink 2); above: Guides/SQL Guide.md
- `de-26` [no-overlap] "safe to rerun a job without dupes" -> ['Concepts/Software Engineering/Idempotence.md'] at rank 54 (bm25 None, blink 41); above: Concepts/Data Processing/Batch Data Processing.md, Guides/Data Pipeline Best Practices.md, FAQ/Am I a Data Engineer.md, CODE_OF_CONDUCT.md, FAQ/What skills do I need to become a Data Engineer.md
- `de-27` [no-overlap] "buy a bigger machine" -> ['Concepts/Software Engineering/Vertical Scaling.md'] at rank 66 (bm25 None, blink 57); above: Concepts/Data Architecture/Data Mart.md, Tools/Programming Languages/Java.md, Tools/Cloud Providers/Google Cloud Platform.md, Guides/Cost Optimization in the Cloud.md, Tools/Databases/Google BigQuery.md
- `de-28` [no-overlap] "spread work across extra boxes" -> ['Concepts/Software Engineering/Horizontal Scaling.md'] at rank 8 (bm25 None, blink 3); above: Guides/Testing Your Data Pipeline.md, Concepts/Data Processing/Queue.md, Community/Meetups.md, Community/Get Involved.md, Concepts/Data Storage/Wide-column Database.md
- `de-29` [no-overlap] "frozen tier for old backups you seldom open" -> ['Tools/Data Stores/Amazon S3 Glacier.md'] at rank 13 (bm25 None, blink 5); above: Tools/Data Ingestion/Stitch Data.md, Tools/Data Ingestion/Fivetran.md, Tools/Databases/YugabyteDB.md, Concepts/Data Ingestion/Change Data Capture.md, Concepts/Data Processing/Queue.md
- `de-30` [no-overlap] "launch docker images without provisioning machines" -> ['Tools/Compute/AWS Fargate.md'] at rank >100-cand (bm25 None, blink 66); above: Tools/Compute/AWS Lambda.md (g1), Tools/Compute/Amazon ECS.md, Guides/Cost Optimization in the Cloud.md, Tools/Programming Languages/Java.md, Tools/Workflow Orchestrators/Mage.md
- `de-31` [no-overlap] "why replicated clusters cannot stay perfect when cables get cut" -> ['Concepts/Software Engineering/CAP Theorem.md'] at rank 20 (bm25 None, blink 9); above: Guides/Testing Your Data Pipeline.md, Concepts/Data Management/Data Contract.md, Tools/Data Processing/Databricks.md, Concepts/Software Engineering/Idempotence.md, Concepts/Data Ingestion/Change Data Capture.md
- `de-32` [no-overlap] "sub-millisecond lookups for a scoreboard" -> ['Concepts/Data Storage/In-Memory Database.md'] at rank 14 (bm25 None, blink 11); above: Concepts/Data Ingestion/Data Ingestion.md, Concepts/Data Storage/Key-Value Database.md, Concepts/Software Engineering/Publisher-Subscriber Pattern.md, Tools/Programming Languages/SQL.md, Tools/Databases/ClickHouse.md
- `de-33` [no-overlap] "thermometer telemetry every second" -> ['Concepts/Data Storage/Timeseries Database.md'] at rank 30 (bm25 None, blink 22); above: Concepts/Data Processing/Queue.md, Tools/Data Quality/DataKitchen.md, Tools/Data Processing/Apache Hadoop.md, Concepts/Software Engineering/CAP Theorem.md, Concepts/Data Ingestion/Data Ingestion.md
- `de-34` [no-overlap] "friend-of-friend recommendations" -> ['Concepts/Data Storage/Graph Database.md'] at rank 4 (bm25 None, blink 3); above: FAQ/Where can I find datasets to practice with.md, CODE_OF_CONDUCT.md, Concepts/Data Storage/Timeseries Database.md
- `de-35` [no-overlap] "broadcast an event to several downstream listeners" -> ['Concepts/Software Engineering/Fan-out.md'] at rank 7 (bm25 None, blink 4); above: Concepts/Data Processing/Message Broker.md, Concepts/Data Processing/Queue.md, Concepts/Software Engineering/Event Sourcing Pattern.md, Concepts/Data Architecture/Medallion Architecture.md, Concepts/Software Engineering/Publisher-Subscriber Pattern.md (g1)
- `de-36` [no-overlap] "a smaller store just for the accounting team" -> ['Concepts/Data Architecture/Data Mart.md'] at rank 19 (bm25 None, blink 8); above: Concepts/Software Engineering/Claim Check Pattern.md, Concepts/Data Architecture/Data Lake.md, Guides/Data Governance Guide.md, Concepts/Data Architecture/Medallion Architecture.md, Concepts/Data Architecture/Data Warehouse.md

### blue-book

- `bb-11` [keyword] "letsencrypt renew certificate" -> ['letsencrypt.md'] at rank 3 (bm25 1, blink 4); above: newsletter/2024_w06.md, newsletter/2024_02.md
- `bb-15` [paraphrase] "when should I bump the major version" -> ['semantic_versioning.md'] at rank 2 (bm25 1, blink 3); above: versioning.md
- `bb-19` [paraphrase] "turn on a computer remotely over the network" -> ['wake_on_lan.md'] at rank 2 (bm25 11, blink 1); above: nas.md
- `bb-22` [paraphrase] "defer a task until a future date in getting things done" -> ['gtd.md'] at rank 10 (bm25 10, blink 9); above: newsletter/2023_w13.md, newsletter/2023_03.md, newsletter/2023_03_28.md, orgmode.md, newsletter/2024_w02.md
- `bb-24` [paraphrase] "update DNS when my home IP address changes" -> ['dynamicdns.md'] at rank 8 (bm25 26, blink 5); above: newsletter/2021.md, newsletter/2021_w41.md, bash_snippets.md, newsletter/2021_10_15.md, newsletter/2021_10.md
- `bb-25` [paraphrase] "memory that detects and corrects bit errors" -> ['ecc.md'] at rank 2 (bm25 2, blink 1); above: ram.md (g1)
- `bb-26` [no-overlap] "tripwire file that alerts you when an intruder touches it" -> ['canary_tokens.md'] at rank 62 (bm25 None, blink 37); above: loki.md, elasticsearch_exporter.md, coding/python/click.md, newsletter/2022_11_25.md, devops/prometheus/blackbox_exporter.md
- `bb-27` [no-overlap] "cramming for an exam without rest" -> ['sleep.md'] at rank 32 (bm25 20, blink 123); above: newsletter/2024.md, newsletter/2024_07.md, newsletter/2024_w31.md, time_management.md, newsletter/2024_07_31.md
- `bb-28` [no-overlap] "they want to numb me and scrape below the gumline" -> ['teeth_deep_cleaning.md'] at rank 71 (bm25 None, blink 46); above: promtail.md, teeth.md, newsletter/2024_01_23.md, newsletter/2024_w04.md, newsletter/2024_07_31.md
- `bb-29` [no-overlap] "postpone costly work till someone asks for it" -> ['lazy_loading.md'] at rank >100-cand (bm25 None, blink 66); above: work_interruption_analysis.md, newsletter/2024_01.md, gtd.md, newsletter/2024_01_23.md, scrum.md
- `bb-30` [no-overlap] "phone app to jot down spending for my bookkeeping" -> ['cone.md'] at rank >100-cand (bm25 None, blink 157); above: jellyfin.md, analytical_web_reading.md, seedvault.md, newsletter/2023.md, newsletter/2022.md
- `bb-31` [no-overlap] "block attackers who keep guessing passwords" -> ['linux/fail2ban.md'] at rank >100-cand (bm25 None, blink 445); above: ferdium.md, docker.md, linux_snippets.md, pass.md, newsletter/2025_01.md
- `bb-32` [no-overlap] "why cooperation emerges among selfish agents" -> ['game_theory.md'] at rank 3 (bm25 None, blink 2); above: architecture/restful_apis.md, newsletter/2023.md
- `bb-33` [no-overlap] "stitching a handmade journal" -> ['book_binding.md'] at rank 20 (bm25 None, blink 14); above: newsletter/2024_01_23.md, newsletter/2024_w04.md, promtail.md, newsletter/2024_01.md, books.md
- `bb-34` [no-overlap] "power up my desktop from my phone" -> ['wake_on_lan.md'] at rank >100-cand (bm25 None, blink 574); above: newsletter/2022_10_27.md, newsletter/2022_w43.md, newsletter/2022_10.md, psu.md, gpu.md
- `bb-35` [no-overlap] "early hints before a spinning platter crashes" -> ['hard_drive_health.md'] at rank 15 (bm25 None, blink 7); above: zfs_storage_planning.md, dancing/shuffle_spins.md, newsletter/2022_w03.md, newsletter/2021_05_11.md, newsletter/2022_01.md

### tldr

- `tl-01` [keyword] "tar extract archive" -> ['common/tar.md'] at rank 7 (bm25 11, blink 4); above: common/atool.md, common/unp.md, common/git-get-tar-commit-id.md, linux/engrampa.md, common/unzip.md
- `tl-10` [keyword] "systemctl restart service" -> ['linux/systemctl.md'] at rank 2 (bm25 1, blink 4); above: linux/systemctl-restart.md
- `tl-12` [keyword] "grep recursive search" -> ['common/grep.md'] at rank 2 (bm25 1, blink 3); above: common/git-grep.md
- `tl-13` [paraphrase] "which process is listening on a port" -> ['common/lsof.md', 'linux/ss.md'] at rank 2 (bm25 1, blink 4); above: common/netstat.md (g1)
- `tl-14` [paraphrase] "copy a file to a remote server over ssh" -> ['common/scp.md'] at rank 2 (bm25 2, blink 4); above: common/ssh-copy-id.md
- `tl-15` [paraphrase] "find files larger than a given size" -> ['common/find.md'] at rank 2 (bm25 1, blink 13); above: linux/size.md
- `tl-16` [paraphrase] "show how much disk space each folder uses" -> ['common/du.md'] at rank 14 (bm25 36, blink 7); above: common/dua.md, common/df.md, linux/sfill.md, windows/sdelete.md, openbsd/df.md
- `tl-18` [paraphrase] "replace text in a file from the command line" -> ['common/sed.md'] at rank 7 (bm25 7, blink 7); above: common/git-sed.md, openbsd/sed.md (g1), linux/sed.md, osx/sed.md (g1), freebsd/sed.md
- `tl-20` [paraphrase] "resize an image" -> ['common/magick-mogrify.md', 'common/magick.md'] at rank 2 (bm25 1, blink 6); above: linux/resize.md
- `tl-25` [no-overlap] "squeeze a folder into one bundle" -> ['common/tar.md'] at rank >100-cand (bm25 None, blink 209); above: common/git-bundle.md, common/bundle.md, common/bundletool.md, common/bundletool-validate.md, common/bundletool-dump.md
- `tl-26` [no-overlap] "who is hogging the cpu" -> ['linux/top.md'] at rank 136 (bm25 None, blink 82); above: linux/taskset.md, linux/cpupower.md, common/cpuctl.md, linux/cpufreq-set.md, linux/cpuid.md
- `tl-27` [no-overlap] "fetch a webpage in the terminal" -> ['common/curl.md'] at rank 94 (bm25 None, blink 58); above: common/carbonyl.md, common/scrapy.md, common/cargo-fetch.md, common/dolt-fetch.md, common/dvc-fetch.md
- `tl-28` [no-overlap] "prove a download was not tampered with" -> ['common/sha256sum.md'] at rank >100-cand (bm25 None, blink 176); above: common/aria2c.md, common/ffsend.md, common/pip-download.md, common/whatwaf.md, common/gh-attestation.md
- `tl-29` [no-overlap] "keep my shell jobs going after I disconnect" -> ['common/tmux.md'] at rank >100-cand (bm25 None, blink 107); above: common/disown.md, linux/jobs.md, common/bg.md, common/jobs.md, common/fg.md
- `tl-30` [no-overlap] "how much ram is left" -> ['linux/free.md'] at rank 38 (bm25 None, blink 19); above: common/jhat.md, sunos/dmesg.md, linux/left-4-dead-2.md, linux/fprintd-delete.md, common/lefty.md
- `tl-31` [no-overlap] "which numeric location does wikipedia map to" -> ['common/dig.md'] at rank >100-cand (bm25 None, blink 391); above: common/wikit.md, windows/set-location.md, windows/where.md, linux/counter-strike-2.md, common/doom.md
- `tl-32` [no-overlap] "when was this box last powered on" -> ['common/uptime.md'] at rank >100-cand (bm25 None, blink 3524); above: common/vagrant-box.md, common/boxes.md, common/box.md, linux/last.md, common/on_ac_power.md
- `tl-33` [no-overlap] "rip the soundtrack from a film clip" -> ['common/ffmpeg.md'] at rank 47 (bm25 None, blink 35); above: windows/clip.md, common/rip.md, common/clip-view.md, common/ges-launch-1.0.md, linux/cliphist.md
- `tl-34` [no-overlap] "peek inside a compressed bundle prior to unpacking" -> ['common/unzip.md'] at rank 35 (bm25 None, blink 16); above: common/git-unpack-objects.md, linux/lz.md, common/unrar.md, common/git-unpack-file.md, common/bzip3.md

## tldr platform near-duplicates in the top 10

Per method: mean number of distinct command names (filename stems) among top-10 notes, and share of queries whose top 10 has a stem repeated across platforms.
| method | mean distinct stems in top 10 | queries with repeated stem |
|---|---|---|
| bm25-notes | 9.3 | 4/34 |
| bm25-pass-boost+alias | 9.3 | 4/34 |
| blink-prefix | 9.5 | 7/34 |
| rrf-10 | 9.5 | 8/34 |
| arctic | 9.6 | 5/34 |
| bm25+arctic rrf-10 | 9.5 | 6/34 |

Examples (best blend, top 10):
- `tl-07` "journalctl": linux/journalctl.md, linux/flatpak-history.md, linux/systemctl-condstop.md, linux/apachectl.md, linux/dmesg.md, osx/apachectl.md, linux/storagectl.md, linux/systemctl-condreload.md, linux/systemctl-log-target.md, linux/systemctl-condrestart.md
- `tl-13` "which process is listening on a port": common/netstat.md, common/lsof.md, common/rcat.md, common/xsp.md, linux/sslstrip.md, windows/netstat.md, common/socat.md, linux/ss.md, common/witr.md, windows/netsh-interface-portproxy.md
- `tl-16` "show how much disk space each folder uses": common/dua.md, common/df.md, linux/sfill.md, windows/sdelete.md, openbsd/df.md, freebsd/df.md, netbsd/df.md, osx/df.md, linux/dysk.md, osx/du.md
- `tl-18` "replace text in a file from the command line": common/git-sed.md, openbsd/sed.md, linux/sed.md, osx/sed.md, freebsd/sed.md, netbsd/sed.md, common/sed.md, windows/replace.md, common/tr.md, common/edit.md
- `tl-21` "count the lines in a file": common/wc.md, osx/wc.md, linux/head.md, common/tail.md, osx/tail.md, common/loc.md, common/scc.md, common/head.md, common/texcount.md, linux/compseq.md
- `tl-22` "follow a log file as new lines are written": common/tail.md, linux/goaccess.md, common/docker-compose-logs.md, linux/script.md, common/docker-container-logs.md, linux/journalctl.md, osx/tail.md, common/git-blame.md, common/tspin.md, common/git-log.md
