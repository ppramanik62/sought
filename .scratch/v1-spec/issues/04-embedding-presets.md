# Embedding model presets

Type: research
Status: resolved

## Question

Which embedding models back the fast, balanced and multilingual presets? For each candidate (static model2vec-style models, small transformer embedders), find its size, dimensions, license, retrieval quality on public benchmarks, multilingual coverage, and how fast it embeds a query and a passage on CPU-only and CUDA Linux machines when run from Rust. Prefer measured numbers from primary sources, and say where a number is an estimate.

## Answer

- Static models are the only option with instant queries, index builds that take seconds, a binary that stays all Rust, and room to embed the model. On the i5-13500H I measured: blink-8M (MIT, Nov 2026) queries in about 10 µs, embeds about 390k passages/s on CPU and makes a 36 MB binary. Its retrieval quality is clearly below transformers (MTEB eng Retrieval 38.9).
- Small English encoders (arctic-embed-xs, mdbr-leaf-ir, bge-small; 22–33M, permissive) fit the keystroke budget at about 4–8 ms per query. They index at only 20–56 passages/s on CPU, which means hours for 100k notes. They also need ONNX Runtime (C++, about +40 MB static), and on published numbers pure-Rust candle is about 8× slower.
- 2026 multilingual options under permissive licences: granite-97m-multilingual-r2 (Apache-2.0, MMTEB retrieval 60.3), bekko-a8m (MIT, 7.7M active params, 56.2), blink-multilingual-64M (static, MIT, 47.5), and harrier-270m and EmbeddingGemma 2 (Apache-2.0) as top-quality but heavy models. embeddinggemma-300m measured 25–31 ms per query and about 5 passages/s here.
- Excluded on licence: jina v5 small and nano (CC BY-NC), and EmbeddingGemma v1 (Gemma Terms). Harrier's Gemma-3 lineage is an open licence question.
- CUDA cannot be part of a self-contained executable, because it needs the user's CUDA 12.8+ or 13 and cuDNN 9. It mainly speeds up indexing.
- Candidate shape for the presets: fast = blink-8M or blink-multilingual-64M; balanced = arctic-embed-xs or mdbr-leaf-ir; multilingual = granite-97m-r2 or bekko-a8m. Final pick goes to the Settings, Index design and evaluation-set tickets.

Findings: [research/embedding-presets.md](../research/embedding-presets.md)
