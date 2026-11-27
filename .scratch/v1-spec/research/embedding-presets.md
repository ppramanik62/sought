# Embedding model presets: candidates for fast, balanced and multilingual

Research for ticket `04-embedding-presets`. Researched 2026-11-26. Scope follows the coordinator's change: v1 ships for **Linux only, as one self-contained executable**. CPU-only machines matter most. CUDA is covered second. Apple Metal is dropped.

This file reports facts and trade-offs. The choice belongs to the Settings and Index design tickets.

Conventions:
- **[measured here]** means I ran it from Rust on one laptop (setup below). Each one is a single run on a desktop that had other work going on, so read it as an order of magnitude, not a benchmark.
- **[estimate]** means I worked it out from other numbers. Each one shows its working.
- Everything else is quoted from the cited source. Model-card scores are the authors' own numbers unless noted otherwise.

## TL;DR

- **Static (model2vec-style) models are the only option that is both instant and embeddable.** A query takes about 10 µs. An index build runs at hundreds of thousands of passages per second on CPU. They need no ONNX Runtime, so the app stays pure Rust. The new **blink** family from MinishLab (Nov 2026) clearly beats the older potion models on retrieval. Retrieval quality is still well below small transformers.
- **Small transformers (22M–118M) fit the per-keystroke budget for a query** (about 4–8 ms measured on CPU). **Indexing is the problem.** At about 20–40 passages/s on a laptop CPU, a 100k-note vault takes hours [estimate below]. They also need ONNX Runtime, a C++ library, linked in. That adds about 40 MB and breaks "all Rust".
- **2026 brought much better small multilingual models with permissive licenses:** granite-embedding-97m-multilingual-r2 (Apache-2.0), harrier-oss-v1-270m (MIT), EmbeddingGemma 2 (Apache-2.0, text part 270M), and bekko (MIT, 7.7M or 25M active parameters). Excluded on license: jina-embeddings-v5 text-small and text-nano (CC BY-NC 4.0) and EmbeddingGemma v1 (Gemma Terms).
- **A natural shape for the presets [suggestion, not a decision]:** fast = blink-8M (English) or blink-multilingual-64M; balanced = a small English encoder such as snowflake-arctic-embed-xs or mdbr-leaf-ir; multilingual = granite-97m-multilingual-r2 or bekko-a8m, with blink-multilingual-64M as the static fallback. The 270M-class models (harrier-270m, EmbeddingGemma 2) score best but cost the most to run on CPU.

## Measurement setup [measured here]

- Machine: Intel Core i5-13500H (16 logical CPUs), 15 GB RAM, Linux. No working NVIDIA driver, so I measured no CUDA numbers.
- Rust 1.98.1. Static models ran through `model2vec-rs` 0.5.1. Transformers ran through `fastembed` 7.8.0, which uses `ort` 2.0.0-rc.15 (ONNX Runtime) on the CPU execution provider. ORT was statically linked from pyke's prebuilt binaries, and fastembed defaults to using every logical core.
- Query: "how do I restore a file from last night's backup" (about 12 tokens). The tables report the median (p50) and p95 of 100 runs for transformers and 1,000 runs for static models, measured after warm-up.
- Passage: a 190-word English paragraph (about 250 tokens). Throughput is the time to embed 128 passages (transformers, batch 32) or 512 passages (static) in one call.
- Source of the harness: `bench/` and `embedtest/` in this session's scratchpad (throwaway; not committed).

## Candidates

### Static models (model2vec / StaticEmbedding)

A static model is a lookup table of token vectors that it mean-pools. It has no transformer layers, so it reads words without their context ([blink-8M card](https://huggingface.co/minishlab/blink-8M)).

| Model | Params | Dim | Licence | Languages | Retrieval quality | Released |
|---|---|---|---|---|---|---|
| minishlab/blink-8M | 7.68M (30,000 × 256 table, 31 MB f32) | 256 | MIT | English | MTEB(eng,v2) Retrieval 38.86, mean 55.35; decontaminated BEIR nDCG@10 46.70 | HF repo created 2026-11-08 |
| minishlab/blink-multilingual-64M | 64.0M (250,000 × 256, 256 MB f32) | 256 | MIT | 117 tagged | MMTEB Retrieval 47.52, mean (task) 51.60; NanoMIRACL 65.41, NanoBEIR-en 47.57 | 2026-11-17 |
| minishlab/potion-retrieval-32M | 32.3M | 512 (MRL 32–512) | MIT | English | MTEB(eng,v2) Retrieval 34.64 | Jan 2025 |
| minishlab/potion-base-8M | 7.56M | 256 | MIT | English | MTEB(eng,v2) Retrieval 31.22 | Oct 2024 |
| minishlab/potion-multilingual-128M | 128M | 256 | MIT | 101 | MMTEB Retrieval 37.86–41.22 (the two MinishLab pages differ) | May 2025 |
| hotchpotch/bekko-static-embedding-v1 | 204.8M (200,000 × 1024) | 1024 (MRL down to 32) | MIT | 40 targeted | MMTEB Retrieval (18 tasks) 49.96; NanoBEIR-en 53.71 | 2026-09-14 |
| sentence-transformers/static-retrieval-mrl-en-v1 | EmbeddingBag 30522 × 1024 | 1024 (MRL) | Apache-2.0 | English | MTEB(eng,v2) Retrieval 33.87; NanoBEIR nDCG@10 50.32 | 2025 |
| sentence-transformers/static-similarity-mrl-multilingual-v1 | about 108M | 1024 | Apache-2.0 | 50 | The card says it is "not intended for retrieval" | 2025 |

Sources: [blink-8M](https://huggingface.co/minishlab/blink-8M), [blink-multilingual-64M](https://huggingface.co/minishlab/blink-multilingual-64M), [model2vec results README](https://github.com/MinishLab/model2vec/blob/main/results/README.md), [potion-retrieval-32M](https://huggingface.co/minishlab/potion-retrieval-32M), [potion-base-8M](https://huggingface.co/minishlab/potion-base-8M), [potion-multilingual-128M](https://huggingface.co/minishlab/potion-multilingual-128M), [model2vec repo](https://github.com/MinishLab/model2vec), [bekko-static-embedding-v1](https://huggingface.co/hotchpotch/bekko-static-embedding-v1), [static-retrieval-mrl-en-v1](https://huggingface.co/sentence-transformers/static-retrieval-mrl-en-v1), [static-similarity-mrl-multilingual-v1](https://huggingface.co/sentence-transformers/static-similarity-mrl-multilingual-v1). Creation dates come from the HF API (`https://huggingface.co/api/models/<id>`).

Notes:
- The blink-8M card scores its competitors on MTEB(eng,v2) (potion-base-8M Retrieval 31.22). The older results README scores potion-base-8M at 31.11 on an earlier MTEB. Compare numbers only within one table.
- For scale, all-MiniLM-L6-v2 (a 22M transformer) scores Retrieval 42.92 in the same README ([results](https://github.com/MinishLab/model2vec/blob/main/results/README.md)). bge-small-en-v1.5 scores 51.68 on MTEB v1 retrieval ([card](https://huggingface.co/BAAI/bge-small-en-v1.5)). Static models remain clearly behind on retrieval.
- I have not checked whether `model2vec-rs` can load bekko-static. It ships in sentence-transformers StaticEmbedding format and as ONNX/OpenVINO, not in model2vec format ([card](https://huggingface.co/hotchpotch/bekko-static-embedding-v1)). It would probably need a small converter or a hand-written loader.

### Small English transformer encoders

| Model | Params | Dim | Licence | Retrieval quality | Query prefix |
|---|---|---|---|---|---|
| MongoDB/mdbr-leaf-ir | 22.6M | (MRL; the card example truncates to 256) | Apache-2.0 | BEIR avg nDCG@10 53.55 (54.03 asymmetric); the card claims #1 on BEIR for ≤100M | yes |
| Snowflake/snowflake-arctic-embed-xs | 22M | 384 | Apache-2.0 | MTEB Retrieval nDCG@10 50.15 | yes |
| Snowflake/snowflake-arctic-embed-s | 33M | 384 | Apache-2.0 | 51.98 | yes |
| BAAI/bge-small-en-v1.5 | 33.4M | 384 | MIT | MTEB Retrieval (15) 51.68 | optional |
| ibm-granite/granite-embedding-small-english-r2 | 47M, 12 layers, 8192 ctx | 384 | Apache-2.0 | BEIR (15) 50.9; MTEB-v2 61.1 | no |

Sources: [mdbr-leaf-ir](https://huggingface.co/MongoDB/mdbr-leaf-ir), [arctic-embed-xs](https://huggingface.co/Snowflake/snowflake-arctic-embed-xs), [bge-small-en-v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5), [granite small r2](https://huggingface.co/ibm-granite/granite-embedding-small-english-r2).

### Multilingual transformer encoders and small decoders

Retrieval columns from IBM's comparison table ([Granite Multilingual R2 blog](https://huggingface.co/blog/ibm-granite/granite-embedding-multilingual-r2), May 2026). This is a vendor table, but it is the only one that puts all of these models side by side.

| Model | Params | Dim | Licence | MTEB Multilingual Retrieval (18) | MTEB Eng Retrieval (10) | Context |
|---|---|---|---|---|---|---|
| intfloat/multilingual-e5-small | 118M (12 layers) | 384 | MIT | 50.9 | 46.5 | 512 |
| ibm-granite/granite-embedding-97m-multilingual-r2 | 97M (12 layers, ModernBERT) | 384 | Apache-2.0 | 60.3 | 50.1 | 32,768 |
| hotchpotch/bekko-embedding-v1-a8m | 7.67M active / 106M total (4 layers) | 384 (MRL) | MIT | 56.2 (author's table) | – | 8,192 |
| hotchpotch/bekko-embedding-v1-a25m | 24.93M active / 123M total (13 layers) | 384 (MRL) | MIT | 57.5 (author's table) | – | 8,192 |
| gte-multilingual-base | 305M | 768 | (not checked) | 57.2 | 50.8 | – |
| ibm-granite/granite-embedding-311m-multilingual-r2 | 311M | 768 (MRL) | Apache-2.0 | 65.2 | 52.6 | 32,768 |
| microsoft/harrier-oss-v1-270m | 268–270M (decoder, `gemma3_text`) | 640 | MIT | 66.4 (IBM table); card: Multilingual MTEB v2 mean 66.5 | 52.1 | 32,768 |
| google/embeddinggemma-300m (v1) | 308M | 768 (MRL 128–768) | **Gemma Terms** | 62.5 | 54.6 | 2,048 |
| google/embeddinggemma-2 | 740M total; **text path 270M** | 768 (MRL) | Apache-2.0, ungated | MMTEB v2 mean 61.36 (card); retrieval not split out | – (Eng v2 mean 68.46) | 8,192 |
| Qwen/Qwen3-Embedding-0.6B | 0.6B (28 layers) | up to 1024 (MRL) | Apache-2.0 | MMTEB Retrieval 64.64 (card) | 61.83 (card, Eng v2) | 32K |
| jinaai/jina-embeddings-v5-text-nano / -small | 239M / 677M | 768 / 1024 | **CC BY-NC 4.0** (excluded) | 63.3 (nano, IBM table) | 58.8 | 32K |

Sources: [multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small), [granite-97m-r2 card](https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2), [Bekko blog](https://huggingface.co/blog/hotchpotch/bekko-embedding), [harrier-270m card](https://huggingface.co/microsoft/harrier-oss-v1-270m), [Bing blog, April 2026](https://blogs.bing.com/search/April-2026/Microsoft-Open-Sources-Industry-Leading-Embedding-Model), [embeddinggemma-300m](https://huggingface.co/google/embeddinggemma-300m), [EmbeddingGemma 2 model card](https://gemma.ai/models/embeddinggemma/model-card-v2/), [EmbeddingGemma 2 blog, Oct 2026](https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2/), [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B), [jina v5 small](https://huggingface.co/jinaai/jina-embeddings-v5-text-small), [jina v5 nano](https://huggingface.co/jinaai/jina-embeddings-v5-text-nano).

Notes on use:
- Query instructions or prefixes: Qwen3 needs a one-sentence instruction on each query, and leaving it out costs about 1–5% ([card](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B)). Harrier also needs one ([card](https://huggingface.co/microsoft/harrier-oss-v1-270m)). e5 needs `query: ` and `passage: ` prefixes ([card](https://huggingface.co/intfloat/multilingual-e5-small)). Bekko needs none ([blog](https://huggingface.co/blog/hotchpotch/bekko-embedding)).
- EmbeddingGemma (v1 and v2) must run in float32 or bfloat16. Under float16 it returns NaN or silently degraded embeddings ([v2 card](https://gemma.ai/models/embeddinggemma/model-card-v2/)).
- Granite 97M has no MRL ([blog](https://huggingface.co/blog/ibm-granite/granite-embedding-multilingual-r2)). It ships ONNX and OpenVINO weights ([card](https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2)).
- Bekko's author points out that granite-97m-r2 scores the lowest of his compared models on all 131 MMTEB tasks (51.9), despite scoring higher on retrieval. He attributes this to retrieval-heavy training ([blog](https://huggingface.co/blog/hotchpotch/bekko-embedding)). For a search app, retrieval is the column that matters.

## Licensing for an MIT/Apache-2.0 app

- **Permissive (MIT or Apache-2.0):** every blink and potion model, both bekko models, both sentence-transformers static models, mdbr-leaf-ir, arctic-embed, bge-small, granite (English and multilingual r2), multilingual-e5-small, harrier-oss-v1, EmbeddingGemma 2 and Qwen3-Embedding (sources in the tables above; licences confirmed via the HF API).
- **EmbeddingGemma v1 (Gemma Terms):** anyone who redistributes it must pass the use restrictions on as "an enforceable provision", give recipients a copy of the agreement, and include a Notice file. The Prohibited Use Policy applies downstream ([Gemma Terms](https://gemma.ai/resources/terms/)). That is workable but awkward for an MIT/Apache app. EmbeddingGemma 2 removes the problem: it is Apache-2.0 and ungated ([v2 card](https://gemma.ai/models/embeddinggemma/model-card-v2/)).
- **Open question:** harrier-oss-v1-270m carries a `gemma3_text` architecture tag, and its card names no base model ([card](https://huggingface.co/microsoft/harrier-oss-v1-270m), [HF API](https://huggingface.co/api/models/microsoft/harrier-oss-v1-270m)). If it was initialised from Gemma 3 weights, Gemma Terms could apply to it as a derivative, whatever its MIT tag says. I have not resolved this. Ask Microsoft or check the paper before shipping it.
- **Excluded:** jina-embeddings-v5-text-small and -nano are CC BY-NC 4.0 ([small](https://huggingface.co/jinaai/jina-embeddings-v5-text-small), [nano](https://huggingface.co/jinaai/jina-embeddings-v5-text-nano)).
- **Runtimes:** `model2vec-rs` is MIT ([repo](https://github.com/MinishLab/model2vec-rs)). candle is MIT/Apache-2.0 ([repo](https://github.com/huggingface/candle)). `fastembed` is Apache-2.0 ([repo](https://github.com/Anush008/fastembed-rs)). `ort` ships LICENSE-MIT and LICENSE-APACHE (both files are in the ort-sys 2.0.0-rc.15 crate source).

## Speed from Rust on Linux

### CPU [measured here, i5-13500H]

| Model | Runtime | Query p50 / p95 | Passages/s (about 250 tokens) | Load from disk |
|---|---|---|---|---|
| blink-8M | model2vec-rs | about 10 µs on first call; about 1 µs on repeats | 394k | 46–57 ms |
| blink-multilingual-64M | model2vec-rs | about 10 µs on first call | about 900k (noisy) | 330–480 ms |
| potion-retrieval-32M | model2vec-rs | about 1 µs | 316k | – (download included) |
| potion-multilingual-128M | model2vec-rs | 13 µs | 51k | – |
| snowflake-arctic-embed-xs (22M) | fastembed/ort | 3.3–3.7 ms / 3.9–4.3 ms | 40–56 | 100–130 ms |
| bge-small-en-v1.5 (33M) | fastembed/ort | 4.8–8.1 ms / 6.1–8.9 ms | 20–41 | 150–200 ms |
| multilingual-e5-small (118M) | fastembed/ort | 7.9–14 ms / 8.9–63 ms | 17–18 | 1.5–4 s (17 MB tokenizer.json) |
| embeddinggemma-300m Q4 (308M; stands in for the 270M-class decoders) | fastembed/ort | 25.2 ms / 28.2 ms | 5.9 | 1.7 s |
| embeddinggemma-300m fp32 | fastembed/ort | 31.3 ms / 37.4 ms | 5.1 | 1.5 s |

Ranges cover two runs. The first run overlapped with model downloads and another process's disk I/O (load average reached 8), so use the lower latencies and higher throughputs as the cleaner numbers.

Published CPU numbers for comparison:
- model2vec-rs on an Apple M3 Pro: 1.13M texts/s single-threaded, 4.93M texts/s on all cores, 30 ms model load (blink-8m) ([model2vec-rs](https://github.com/MinishLab/model2vec-rs)). This is not Linux, but it shows the same order of magnitude as my numbers.
- Bekko on a Ryzen 9 7950X with OpenVINO: a8m 364 docs/s, a25m 134 docs/s. 100k documents take about 5 minutes with a8m and about 80 minutes with multilingual-e5-large ([Bekko blog](https://huggingface.co/blog/hotchpotch/bekko-embedding)). The author found OpenVINO the fastest CPU backend. There is no maintained pure-Rust OpenVINO path that I checked, so for us that number is an upper bound.
- Rust backends compared (all-MiniLM-L6-v2, Apple M4 Max): batch-1 short-text p50 of 1.10 ms for ort and 1.71 ms for fastembed, against **8.15 ms for candle**. At batch 32 on long text, candle managed 31 embeddings/s against 261 for ort ([rust-embedding-bench](https://github.com/jerrythomas/rust-embedding-bench), [REPORT](https://raw.githubusercontent.com/jerrythomas/rust-embedding-bench/main/REPORT.md)). Pure-Rust candle was about 8× slower than ONNX Runtime for transformer encoders on that machine. That is the price of "all Rust" for the transformer presets.
- The same report found that naive dynamic int8 quantisation cut memory by about 50% but did not speed things up, and it lowered cosine similarity to 0.96 ([REPORT](https://raw.githubusercontent.com/jerrythomas/rust-embedding-bench/main/REPORT.md)).

### What this means for the targets [estimate]

- **Per-keystroke query (one frame is about 16 ms at 60 Hz):** static models use well under 1% of the frame. The 22–33M English encoders take about 4–8 ms, which fits but leaves less room for retrieval and rendering. multilingual-e5-small takes about 8–14 ms, which is borderline. A 270M–300M-class model does not fit: embeddinggemma-300m Q4 measured 25 ms p50 [measured here]. The UI can still update word results every frame and run the semantic query after a short debounce. That choice belongs to the ranking and startup tickets.
- **Index build, 100k notes:** assume about 3 passages per note, so about 300k passages of about 250 tokens [assumption; the index-design ticket will give the real ratio].
  - Static models: about 300k ÷ 300k/s ≈ **1 s** of embedding compute. Disk reading and parsing dominate.
  - arctic-embed-xs at about 40–56/s: about 300k ÷ 50 ≈ **1.7 hours**.
  - bge-small at 20–41/s: **2–4 hours**. multilingual-e5-small at about 18/s: **about 4.6 hours**.
  - Bekko-a8m, scaled from the author's 7950X/OpenVINO number (364/s): **about 15 minutes**. On ort with this laptop's CPU, expect slower [estimate].
  - 270M–300M-class models (harrier-270m, EmbeddingGemma 2 text): embeddinggemma-300m Q4 ran at 5.9 passages/s, so 300k ÷ 5.9 ≈ **14 hours** on this laptop. On CPU these are realistic only for small vaults or overnight indexing.
  - At 20k notes, divide every figure by 5.

### CUDA (no local measurement; published numbers only)

- On an H100 with 512-token chunks: granite-97m-multilingual-r2 2,534 docs/s, granite-311m-r2 1,828 docs/s, granite small English r2 199 docs/s. IBM's table and text disagree for the 97M (the text says "nearly 2,900") ([97m card](https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2), [small English r2 card](https://huggingface.co/ibm-granite/granite-embedding-small-english-r2)). An H100 is far beyond a typical desktop GPU. Consumer cards will be slower [estimate].
- Bekko was also measured up to an RTX 5090, but the blog does not quote the GPU numbers in text ([blog](https://huggingface.co/blog/hotchpotch/bekko-embedding)).
- **Packaging cost of CUDA:** ONNX Runtime 1.30's CUDA builds need CUDA 12.8+ or 13.0 with cuDNN 9.x on the user's machine, and cuDNN 8 and 9 builds are not interchangeable ([ORT CUDA EP](https://onnxruntime.ai/docs/execution-providers/CUDA-ExecutionProvider.html)). `ort` enables CUDA through a Cargo feature and silently falls back to CPU if the provider fails to register ([ort docs](https://raw.githubusercontent.com/pykeio/ort/main/docs/content/perf/execution-providers.mdx)). A CUDA path therefore cannot be part of a single self-contained executable. It would depend on the user's CUDA install. candle's CUDA backend has the same kind of dependency ([candle](https://github.com/huggingface/candle)). CUDA mainly speeds up the index build, which static models already finish in seconds.

## Embedding the model in the binary (`include_bytes!`)

What I measured [measured here, release build, stripped]:

| Binary | Size | Time to load the embedded model | Process wall time incl. first query |
|---|---|---|---|
| model2vec-rs alone, no model | 2.96 MB | – | – |
| + blink-8M embedded (31 MB f32 + 0.7 MB tokenizer) | **36.4 MB** | 46–50 ms (`StaticModel::from_bytes`) | 110–120 ms |
| + blink-multilingual-64M embedded (256 MB f32 + 8.3 MB tokenizer) | **269 MB** | 330–400 ms | about 0.9–1.1 s (includes a 0.6 s int8 quantisation the test also ran) |
| fastembed + ort (CPU, statically linked ORT) + tokenizers + hf-hub, no model | 43.3 MB unstripped | – | – |

Other facts:
- `model2vec-rs` loads from in-memory bytes (`from_bytes`, `from_borrowed`) for embedded use, and `quantize_int8()` converts a model to int8 ([repo](https://github.com/MinishLab/model2vec-rs); signatures in crate source 0.5.1). Converting blink-8M took about 60 ms and dropped the query time to about 7.5 µs [measured here]. If the int8 table were stored pre-quantised, an embedded blink-8M would need about 8 MB instead of 31 MB [estimate: 30,000 × 256 bytes + scales], and blink-multilingual-64M about 64 MB instead of 256 MB [estimate].
- Bekko-static ships int8 ONNX at 52 MB for 256 dimensions and 26 MB for 128 ([card](https://huggingface.co/hotchpotch/bekko-static-embedding-v1)).
- ONNX model files [measured here, downloaded by fastembed]: arctic-embed-xs 90 MB, bge-small 133 MB, multilingual-e5-small 470 MB plus a 17 MB tokenizer. Bekko's compact ONNX artifacts are 124 MiB (a8m) and 190 MiB (a25m), with int8 embeddings ([blog](https://huggingface.co/blog/hotchpotch/bekko-embedding)). EmbeddingGemma 2's text part is 270M params, about 1.1 GB in fp32 [estimate: 270M × 4 bytes]. The card shows no official quantised builds ([v2 card](https://gemma.ai/models/embeddinggemma/model-card-v2/)).
- ONNX Runtime itself: `ort`'s prebuilt binaries link statically by default (`cargo:rustc-link-lib=static=onnxruntime` in ort-sys build/main.rs). `ort` docs say to prefer static linking "if your execution providers support it" ([linking docs](https://raw.githubusercontent.com/pykeio/ort/main/docs/content/setup/linking.mdx)). A self-contained CPU binary with ORT is therefore possible, at roughly +40 MB [estimate from the 43 MB bench binary against the 3 MB model2vec-only binary]. The result is no longer all Rust.
- Startup: the window target is 200 ms. An embedded blink-8M is ready in about 50 ms and can load on a background thread. Loading a 256 MB embedded table takes about 0.3–0.4 s, which is too slow for the critical path but fine off-thread. A 470 MB ONNX model loaded in 1.5–4 s here, so word results would have to show first. The startup-sequence item on the map already expects that.

**Embeddability verdict [estimate based on the above]:**
- **Easy to embed:** blink-8M and potion-base-8M (about 31 MB f32, about 8 MB int8).
- **Possible to embed but heavy:** blink-multilingual-64M (256 MB f32, about 64 MB int8), potion-retrieval-32M (129 MB f32, about 32 MB int8), arctic-xs and mdbr-leaf-ir (about 90 MB ONNX plus about 40 MB ORT).
- **Better downloaded on first run:** multilingual-e5-small, granite-97m, bekko transformer models (124–470 MB plus ORT), and every 270M+ model.

## Candidate presets (facts for the Settings and Index design tickets)

| Preset | Leading candidate | Alternatives | Why | Main cost |
|---|---|---|---|---|
| **Fast** | blink-8M (English, MIT) | potion-retrieval-32M; blink-multilingual-64M if fast must also be multilingual | µs-scale queries, index in seconds, embeddable at 36 MB, pure Rust | Retrieval well below transformers (MTEB eng Retrieval 38.86 against about 50+) |
| **Balanced** | snowflake-arctic-embed-xs or mdbr-leaf-ir (22M, Apache-2.0) | bge-small-en-v1.5 (MIT); granite-small-english-r2 for 8k context | About 4 ms queries; BEIR about 50–54 | Hours to index 100k notes on CPU; needs ORT (C++, +40 MB) or a slower pure-Rust candle path; English only |
| **Multilingual** | granite-embedding-97m-multilingual-r2 (Apache-2.0) or bekko-embedding-v1-a8m (MIT) | blink-multilingual-64M (static); multilingual-e5-small (older, weaker); harrier-270m / EmbeddingGemma 2 as a top-quality option for GPU or small vaults | MMTEB retrieval 56–60 at under 100M params; bekko-a8m has only 7.7M active params | Same ORT dependency; granite is 12 layers, so slow on CPU [estimate similar to e5-small]; bekko's speed is published only for OpenVINO |

Open points for later tickets:
- Retrieval quality on Markdown note passages is unknown. Every number above comes from public benchmarks. The evaluation-set ticket (06) should rank the finalists on real vault data.
- Whether a pure-Rust (candle) transformer path is fast enough, or whether the project accepts ONNX Runtime as a C++ dependency.
- Harrier's licence lineage (see Licensing).
- None of the transformer candidates above have been measured on CUDA from Rust.
