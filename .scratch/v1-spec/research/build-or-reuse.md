# Build or reuse: word index, vector index, embedding runtime, Markdown parser

Research for ticket `03-build-or-reuse`. Checked 2026-11-26. Facts carry a source link. Lines marked **Estimate** are my own reasoning, not taken from a source. Lines marked **Measured** come from the micro-benchmark described in [Appendix A](#appendix-a-flat-scan-micro-benchmark).

Constraints this is judged against (from `map.md`): all Rust, local only, Linux and macOS, MIT or Apache-2.0 project license, results within one frame per keystroke at 20k notes (about 100k passages), usable at 100k notes (about 500k passages, **Estimate** at the same passages-per-note ratio), window visible within 200 ms of launch, so each index's cold-open cost matters.

"Pure Rust" below means no C/C++ compiled into the binary. Several popular crates are Rust wrappers over C/C++; that is flagged per option because it affects cross-compiling, macOS notarized builds and the "everything in Rust" note.

---

## 1. Word index

### Options

| Crate | Latest | Released | License | Pure Rust? | Notes |
|---|---|---|---|---|---|
| tantivy | 0.27.0 | 2026-10-17 | MIT | Mostly; default feature `columnar-zstd-compression` pulls in `zstd` (C) | Lucene-style library |
| SeekStorm | 5.2.1 | 2026-11-23 | Apache-2.0 | (not checked) | Lexical + vector + hybrid in one engine |
| bm25 | 2.3.2 | 2025-09-07 | MIT | Yes | In-memory BM25 scorer and small engine |
| probly-search | 2.0.1 | 2024-07-03 | MIT | Yes | In-memory, last release over two years ago |
| SQLite FTS5 via rusqlite (`bundled`) | rusqlite 0.43.0 | 2026-11-15 | MIT (rusqlite); SQLite is public domain | No, SQLite is C | |
| Build our own on `fst` + `roaring` | fst 0.4.7 / roaring 0.12.0 | 2021-06-06 / 2026-10-28 | Unlicense/MIT; MIT OR Apache-2.0 | Yes | |

Version, date and license data from the crates.io API: [tantivy](https://crates.io/crates/tantivy), [seekstorm](https://crates.io/crates/seekstorm), [bm25](https://crates.io/crates/bm25), [probly-search](https://crates.io/crates/probly-search), [rusqlite](https://crates.io/crates/rusqlite), [fst](https://crates.io/crates/fst), [roaring](https://crates.io/crates/roaring).

### tantivy

- Maintained by Quickwit; repo pushed 2026-11-25, about 16.5k stars, 535 open issues ([GitHub](https://github.com/quickwit-oss/tantivy)). 23.1M total downloads, 5.9M in the last 90 days ([crates.io](https://crates.io/crates/tantivy)).
- Still 0.x. Every minor release has a "Breaking change" section; 0.27.0 raised MSRV to 1.88 and the unreleased next version raises it to 1.91 ([CHANGELOG](https://github.com/quickwit-oss/tantivy/blob/main/CHANGELOG.md)).
- Claims "Tiny startup time (<10ms), perfect for command-line tools" and has an `Mmap directory` ([README](https://github.com/quickwit-oss/tantivy#features)). Mmap is a default feature ([Cargo.toml](https://github.com/quickwit-oss/tantivy/blob/main/Cargo.toml)).
- Has BM25 scoring "the same as Lucene", phrase queries, configurable positions/term frequencies, stemming for 17 Latin languages, incremental indexing, compressed doc store ([README](https://github.com/quickwit-oss/tantivy#features)).
- Per-keystroke building blocks exist in the public API: `PhrasePrefixQuery`, `FuzzyTermQuery::new_prefix`, `RegexQuery`, `MoreLikeThisQuery` ([query/mod.rs](https://github.com/quickwit-oss/tantivy/blob/main/src/query/mod.rs), [fuzzy_query.rs](https://github.com/quickwit-oss/tantivy/blob/main/src/query/fuzzy_query.rs)). A `snippet` module provides highlighted snippets ([src/snippet](https://github.com/quickwit-oss/tantivy/tree/main/src/snippet)), which is relevant to why-it-matched marks.
- Default features include `columnar-zstd-compression`, which enables the `zstd` crate (C library). `lz4-compression` uses `lz4_flex` (pure Rust). Turning off default features and re-enabling the rest gives a pure-Rust build ([Cargo.toml features](https://github.com/quickwit-oss/tantivy/blob/main/Cargo.toml)).
- 0.27 replaced the unmaintained `rust-stemmers` with `frostem` ([CHANGELOG](https://github.com/quickwit-oss/tantivy/blob/main/CHANGELOG.md)).
- Published benchmark: [tantivy-search.github.io/bench](https://tantivy-search.github.io/bench/), harness at [search-benchmark-game](https://github.com/quickwit-oss/search-benchmark-game). Those are server-scale corpora, not 100k short passages.
- Trade-off: much of tantivy (aggregations, JSON fields, segment plugins, the `jitexpr` work in 0.27) targets Quickwit's log-search use case, so we would carry API churn for features we do not use ([CHANGELOG](https://github.com/quickwit-oss/tantivy/blob/main/CHANGELOG.md)).

### SeekStorm

- Apache-2.0, "Sub-millisecond lexical, vector & hybrid search in Rust", usable as a library ([README](https://github.com/SeekStorm/SeekStorm)).
- Built-in vector side: IVF ANN index, "embedded Model2Vec inference", F32/I8, RRF fusion of lexical and vector results, KWIC highlighting, typo tolerance, query completion, "instant search", RAM or memory-mapped files ([README](https://github.com/SeekStorm/SeekStorm)).
- Author benchmark: 0.3 ms average lexical latency on 5M Wikipedia docs, P99 0.8-6.8 ms; claims 7x lower latency than the better of Lucene and Tantivy ([README benchmarks](https://github.com/SeekStorm/SeekStorm#benchmarks)). Author-published, not independently checked here.
- Adoption is small: 2,709 downloads in the last 90 days versus tantivy's 5.9M ([crates.io](https://crates.io/crates/seekstorm)); about 1.9k stars, 13 open issues ([GitHub](https://github.com/SeekStorm/SeekStorm)). The README describes it as "Independent & bootstrapped", so bus factor is a real question.
- Not checked: whether its build is pure Rust, and its cold-open time on a small index.

### bm25 crate

- Three layers: sparse "BM25 embedder", scorer, and "a fast, light-weight, in-memory keyword search engine"; multilingual tokenizer with stemming, stop words, language detection ([README](https://github.com/Michael-JB/bm25)).
- In-memory only: no on-disk format, so every launch rebuilds or deserializes the whole thing (**Estimate**: the cold-open cost then scales with corpus size, unlike an mmap index).
- No phrase or prefix queries mentioned in the README ([README](https://github.com/Michael-JB/bm25)).
- High download count (4.4M in 90 days) but 78 stars ([crates.io](https://crates.io/crates/bm25), [GitHub](https://github.com/Michael-JB/bm25)); likely pulled in transitively.

### probly-search

- Last release 2024-07-03, last push the same day ([crates.io](https://crates.io/crates/probly-search), [GitHub](https://github.com/quantleaf/probly-search)). Treat as unmaintained.

### SQLite FTS5

- Available through rusqlite's `bundled` feature (compiles SQLite's C source). Not pure Rust. rusqlite 0.43.0 released 2026-11-15 ([crates.io](https://crates.io/crates/rusqlite)).
- Would also give a single file for note metadata, and `sqlite-vec` could sit beside it (see section 2).

### Building our own word index

What it would take, all **Estimate**:

- Pieces: a tokenizer (Unicode word segmentation, lowercasing, optional stemming), a term dictionary that supports prefix lookup (the `fst` crate does this and is what tantivy's term dictionary historically forked as [tantivy-fst](https://crates.io/crates/tantivy-fst)), postings lists (`roaring` bitmaps or delta-encoded `u32` vectors), BM25 scoring, a phrase check (positions), snippet extraction, and an on-disk format that can be mmapped.
- At 100k passages the postings fit in RAM comfortably; size is likely tens of MB (**Estimate**).
- Rough effort: a usable version is 2-4 weeks for one person; matching tantivy on phrase queries, fuzzy prefix, crash-safe incremental updates and segment merging is months (**Estimate**).
- Upside: a format shaped for per-keystroke prefix search on short passages, no 0.x API churn, no C. Downside: correctness and crash-safety are on us.

---

## 2. Vector index

### What a flat scan costs (measured)

On this machine (Intel i5-13500H, 16 threads, Rust 1.98.1, `-C target-cpu=native`, plain loops with no SIMD intrinsics, data warm in RAM), median of 15 runs, scanning every vector and computing one score each:

| Vectors | Dims | f32 1 thread | f32 8 threads | int8 1 thread | int8 8 threads | binary (Hamming) 1 thread | f32 size | int8 size |
|---|---|---|---|---|---|---|---|---|
| 100k | 256 | 8.0 ms | 3.1 ms | 4.1 ms | 1.5 ms | 0.2 ms | 102 MB | 26 MB |
| 100k | 384 | 11.6 ms | 4.9 ms | 5.9 ms | 2.1 ms | 0.5 ms | 154 MB | 38 MB |
| 500k | 256 | 39.3 ms | 14.8 ms | 20.8 ms | 6.7 ms | 1.9 ms | 512 MB | 128 MB |
| 500k | 384 | 57.7 ms | 25.2 ms | 29.2 ms | 10.3 ms | 2.5 ms | 768 MB | 192 MB |

**Measured.** Code and method in [Appendix A](#appendix-a-flat-scan-micro-benchmark). Top-k selection is not included and adds little (**Estimate**).

What this says about the targets (**Estimate**, from the table): one frame is 16.7 ms at 60 Hz, 8.3 ms at 120 Hz. At 20k notes (about 100k passages), a multithreaded flat scan in f32 or int8 fits a 60 Hz frame with room to spare, and int8 fits a 120 Hz frame. At 100k notes (about 500k passages), f32 flat scan does not fit a frame and needs 512-768 MB of RAM; int8 with 8 threads is near one 60 Hz frame; a binary first pass then rescoring the top few hundred in int8 or f32 stays well under a frame. Optimized SIMD kernels (see `simsimd` below) would lower all of these.

Cold open for a flat file: an mmap is near-free at open, and pages fault in on first scan; a cold disk read of 38-154 MB at NVMe speeds is tens of ms (**Estimate**). The first query after launch pays that cost, not the window.

### Options

| Crate | Latest | Released | License | Pure Rust? | Algorithm | On-disk / mmap |
|---|---|---|---|---|---|---|
| Flat scan (our code) | - | - | ours | Yes | exact | yes, trivially |
| simsimd (kernels only) | 6.5.16 | 2026-03-07 | Apache-2.0 | No (C) | distance kernels | - |
| hnsw_rs | 0.3.5 | 2026-10-09 | MIT OR Apache-2.0 | Yes | HNSW | vectors mmappable, graph is deserialized |
| instant-distance | 0.6.1 | 2023-06-26 | MIT OR Apache-2.0 | Yes | HNSW | **repo archived** |
| arroy | 0.9.0 | 2026-10-22 | MIT | No (LMDB is C) | Annoy-style random-projection trees | LMDB mmap |
| hannoy | 0.3.0 | 2026-10-22 | MIT | No (LMDB is C) | HNSW | LMDB mmap |
| usearch | 2.26.6 | 2026-10-31 | Apache-2.0 | No (C++ core) | HNSW | yes |
| sqlite-vec | 0.1.9 | 2026-05-18 | MIT/Apache-2.0 | No (C) | brute force in `vec0` tables | SQLite file |
| lancedb | 0.41.0 | 2026-10-29 | Apache-2.0 | (not checked) | IVF-PQ and others | Lance files |
| diskann | 0.62.0 | 2026-11-12 | MIT | (not checked) | Vamana graph | disk |

Version, date and license data from crates.io: [simsimd](https://crates.io/crates/simsimd), [hnsw_rs](https://crates.io/crates/hnsw_rs), [instant-distance](https://crates.io/crates/instant-distance), [arroy](https://crates.io/crates/arroy), [hannoy](https://crates.io/crates/hannoy), [usearch](https://crates.io/crates/usearch), [sqlite-vec](https://crates.io/crates/sqlite-vec), [lancedb](https://crates.io/crates/lancedb), [diskann](https://crates.io/crates/diskann).

### Notes per option

- **hnsw_rs**: pure-Rust HNSW with multithreaded insert/search, filtering during search, and dump/reload. The README says mmap is possible "on dumped data (not on graph part)", so the graph is deserialized at load ([README](https://github.com/jean-pierreBoth/hnswlib-rs)). Cold-open cost therefore grows with index size (**Estimate**). x86 SIMD needs the `simdeez_f` feature; portable SIMD needs nightly ([README](https://github.com/jean-pierreBoth/hnswlib-rs#building)). Repo pushed 2026-11-25, 258 stars; GitHub reports its license as NOASSERTION while crates.io says MIT/Apache-2.0 ([GitHub API](https://api.github.com/repos/jean-pierreBoth/hnswlib-rs), [crates.io](https://crates.io/crates/hnsw_rs)), so the license files should be checked before shipping.
- **instant-distance**: the GitHub repo (now at `djc/instant-distance`) is archived, last release 2023-06-26 ([GitHub](https://github.com/djc/instant-distance), [crates.io](https://crates.io/crates/instant-distance)). Rule out.
- **arroy**: Meilisearch's Rust port of Annoy on LMDB; "Index creation is separate from lookup" but supports incremental updates; "Generally slower due to the log(n) lookups and non-aligned vectors due to LMDB" ([README](https://github.com/meilisearch/arroy)).
- **hannoy**: HNSW on LMDB, "based on arroy"; graph edges stored as roaring bitmaps, "~200 bytes per vector"; dynamic insert/delete without full re-index ([README](https://github.com/nnethercott/hannoy)). Meilisearch itself depends on it (PR "Use latest version of hannoy to use nested rtxns", merged 2026-03-05: [meilisearch#6184](https://github.com/meilisearch/meilisearch/pull/6184)). Depends on `heed` ([Cargo.toml](https://github.com/nnethercott/hannoy/blob/main/Cargo.toml)), which wraps the LMDB C library ([heed README](https://github.com/meilisearch/heed)); the `lmdb-master-sys` crate is listed as Apache-2.0 on [crates.io](https://crates.io/crates/lmdb-master-sys). Because LMDB is mmap-based, open is cheap and reads are zero-copy (**Estimate** from the LMDB design described in the [hannoy README](https://github.com/nnethercott/hannoy#motivation)).
- **usearch**: core is "a header-only C++ 20 library" ([README](https://github.com/unum-cloud/USearch)). The Rust binding builds it with CMake; there is a `stub` feature with a brute-force stand-in "never for shipping" ([rust/README](https://github.com/unum-cloud/USearch/blob/main/rust/README.md)). The main-branch Rust README describes an API (`DenseIndex::load_ram`, arenas, executors) that looks like a large rework compared with the published 2.x crate (**Estimate**; check before depending on it).
- **sqlite-vec**: "Written in pure C", "pre-v1, so expect breaking changes", brute-force `vec0` virtual tables with float, int8 and binary vectors ([README](https://github.com/asg017/sqlite-vec)). Last push and release 2026-05-18, 252 open issues ([GitHub](https://github.com/asg017/sqlite-vec)), so activity has slowed.
- **simsimd**: SIMD distance kernels (C, Apache-2.0) ([crates.io](https://crates.io/crates/simsimd)). Last release 2026-03-07. USearch now credits a successor kernel library, NumKong ([USearch README](https://github.com/unum-cloud/USearch)).
- **lancedb / diskann**: both target large on-disk or server workloads ([crates.io lancedb](https://crates.io/crates/lancedb), [crates.io diskann](https://crates.io/crates/diskann)). Dependency weight and pure-Rust status not checked; likely heavier than needed for 500k vectors (**Estimate**).

### Building our own vector index

**Estimate** throughout:

- Flat scan over an mmapped, contiguous `[i8]` or `[f32]` file plus a top-k heap: a few hundred lines. The `wide` crate (Zlib OR Apache-2.0 OR MIT, [crates.io](https://crates.io/crates/wide)) or `std::arch` gives SIMD on stable Rust.
- Binary quantization first pass plus int8/f32 rescoring: a few hundred more lines; measured above to stay under 3 ms single-threaded for the first pass at 500k vectors.
- IVF (k-means centroids, scan the nearest few lists): about one to two weeks including tuning and incremental updates.
- HNSW from scratch with a mmappable graph and deletes: several weeks to get right, which is the gap hnsw_rs and hannoy fill.

---

## 3. Embedding model runtime

### Options

| Crate | Latest | Released | License | Pure Rust? | What it runs |
|---|---|---|---|---|---|
| model2vec-rs | 0.5.1 | 2026-11-24 | MIT (license file) | Default `onig` tokenizer backend is C; `fancy-regex` feature is pure Rust | Model2Vec static embeddings only |
| candle (candle-core / candle-transformers) | 0.11.1 | 2026-10-31 | MIT OR Apache-2.0 | Yes on CPU; optional MKL / Accelerate / CUDA / Metal | Transformers in Rust (BERT, JinaBert, many more) |
| ort | 2.0.0-rc.15 | 2026-10-19 | MIT OR Apache-2.0 (ONNX Runtime itself is C++; its license not re-verified, see section 5) | No by default | Any ONNX model through Microsoft ONNX Runtime |
| tract | 0.23.10 | 2026-11-24 | MIT OR Apache-2.0 | Yes | ONNX / NNEF models |
| burn | 0.22.1 | 2026-11-09 | MIT OR Apache-2.0 | Yes (backend dependent) | Full DL framework |
| fastembed | 7.8.0 | 2026-11-22 | Apache-2.0 | No (uses ort), some models via candle | Ready-made embedding/reranker pipelines |
| tokenizers | 0.23.2 | 2026-11-20 | Apache-2.0 | | HF tokenizers, needed by most of the above |

Data from crates.io: [model2vec-rs](https://crates.io/crates/model2vec-rs), [candle-core](https://crates.io/crates/candle-core), [ort](https://crates.io/crates/ort), [tract](https://crates.io/crates/tract), [burn](https://crates.io/crates/burn), [fastembed](https://crates.io/crates/fastembed), [tokenizers](https://crates.io/crates/tokenizers). model2vec-rs uses `license-file` so crates.io shows "non-standard"; the file is MIT ([Cargo.toml](https://github.com/MinishLab/model2vec-rs/blob/main/Cargo.toml), [README license](https://github.com/MinishLab/model2vec-rs#license)).

### model2vec-rs

- Inference only for Model2Vec static embedding models, which are distilled from sentence transformers ([README](https://github.com/MinishLab/model2vec-rs)). Static means each token has a fixed vector and the passage vector is pooled, so there is no transformer forward pass at query time.
- Author benchmark on an Apple M3 Pro, 666,808 Wikipedia paragraphs averaging 16.5 words: 1.13M texts/s single thread, 4.93M texts/s on all cores, **30 ms model load** ([README Performance](https://github.com/MinishLab/model2vec-rs#performance)). At those rates, embedding 100k passages takes well under a second, and embedding a query per keystroke costs microseconds (**Estimate** from the author's numbers; our passages are longer than 16.5 words).
- Loads from a path, from Hugging Face Hub, or from bytes (`from_bytes`, so a model can be compiled into the binary); `local-only` feature disables downloads; `quantize_int8` at load time with cosine above 0.9997 versus f32 ([README](https://github.com/MinishLab/model2vec-rs)).
- Default features are `onig` and `hf-hub`; `onig` uses the Oniguruma C library through `tokenizers`; a `fancy-regex` feature is the alternative ([Cargo.toml](https://github.com/MinishLab/model2vec-rs/blob/main/Cargo.toml), [README feature flags](https://github.com/MinishLab/model2vec-rs#feature-flags)).
- Listed English models include potion-base-8M (7.5M params) and potion-retrieval-32M ([README Models](https://github.com/MinishLab/model2vec-rs#models)). Quality versus transformer models is for the Embedding presets ticket.
- Small project: 240 stars, 0 open issues, pushed 2026-11-23 ([GitHub](https://github.com/MinishLab/model2vec-rs)).

### candle

- Hugging Face's "minimalist ML framework for Rust"; "Optimized CPU backend with optional MKL support for x86 and Accelerate for macs"; CUDA and Metal backends; "Serverless (on CPU), small and fast deployments" is a stated goal ([README](https://github.com/huggingface/candle)).
- Examples include BERT and JinaBert "useful for sentence embeddings" ([README](https://github.com/huggingface/candle#readme)).
- Weights can be memory-mapped: `VarBuilder::from_mmaped_safetensors` ([var_builder.rs](https://github.com/huggingface/candle/blob/main/candle-nn/src/var_builder.rs)), so model open time can stay low even for a 100+ MB model, with pages loaded on first inference (**Estimate**).
- Still 0.x (0.11.1); about 21.4k stars, 1,015 open issues ([GitHub](https://github.com/huggingface/candle)).
- fastembed already uses candle for several models (`bert-text`, `qwen3`, `nomic-v2-moe` features), including a Metal path on Apple silicon ([fastembed README](https://github.com/Anush008/fastembed-rs)).

### ort

- "primarily a wrapper for Microsoft's ONNX Runtime library" ([README](https://github.com/pykeio/ort)). Built against ONNX Runtime v1.31.0 per the README badge.
- The 2.0 line has been in pre-release since 2.0.0-alpha.1 (2023-11-22) and 2.0.0-rc.1 (2024-03-28); latest is rc.15 ([crates.io versions](https://crates.io/crates/ort/versions)).
- Default feature `download-binaries` fetches prebuilt ONNX Runtime from pyke's CDN at build time; alternatives are linking your own static build or `load-dynamic` at runtime ([cargo features doc](https://github.com/pykeio/ort/blob/main/docs/content/setup/cargo-features.mdx), [linking](https://ort.pyke.io/setup/linking)). This is a build-time network fetch, not a runtime one.
- Since rc.12, "alternative backends" (`ort-tract`, `ort-candle`) implement the ONNX Runtime C API over pure-Rust engines; the docs call them experimental ([backends](https://ort.pyke.io/backends)).
- On macOS, when no execution provider is registered, ort's auto device policy registers CoreML ([fastembed README](https://github.com/Anush008/fastembed-rs)).

### tract

- Sonos' inference engine, used in production for wake-word and speech recognition; loads ONNX and NNEF; MSRV 1.91; the `tract` crate is "the authoritative public API" and the internal crates (`tract-onnx` etc.) "are not stable surface" ([README](https://github.com/sonos/tract)).
- GitHub reports the license as NOASSERTION (dual-licensed files), crates.io says MIT OR Apache-2.0 ([GitHub API](https://api.github.com/repos/sonos/tract), [crates.io](https://crates.io/crates/tract)).

### fastembed

- Embedding and reranking pipelines over ort, plus candle for some models; "No Tokio runtime needed" ([README](https://github.com/Anush008/fastembed-rs)). Pins `ort = "=2.0.0-rc.15"` in its example ([README](https://github.com/Anush008/fastembed-rs)), so it inherits ort's RC status and C++ dependency.

### Building our own runtime

**Estimate**:

- For static (Model2Vec-style) models, inference is tokenize, look up rows in an embedding table, mean-pool, normalize. That is under a few hundred lines on top of `tokenizers` and `safetensors`; model2vec-rs is essentially this.
- For a transformer encoder (BERT-class), writing our own forward pass on CPU is a few thousand lines plus matmul kernels (`gemm` or `faer`); candle already does this. Not worth building.

---

## 4. Markdown parser

| Crate | Latest | Released | License | Model | Source positions |
|---|---|---|---|---|---|
| pulldown-cmark | 0.13.6 | 2026-10-30 | MIT | pull parser, event iterator | `into_offset_iter()` yields `(Event, Range)` |
| comrak | 1.2.0 | 2026-11-23 | BSD-2-Clause | AST in a typed arena | `sourcepos` option |
| markdown (markdown-rs) | 1.0.0 | 2025-04-23 | MIT | mdast AST | positions in AST |

Data from crates.io: [pulldown-cmark](https://crates.io/crates/pulldown-cmark), [comrak](https://crates.io/crates/comrak), [markdown](https://crates.io/crates/markdown).

- **pulldown-cmark**: "Fast; a bare minimum of allocation and copying"; `into_offset_iter()` gives source byte ranges per event ([README](https://github.com/pulldown-cmark/pulldown-cmark)). Options include YAML (`---`) and `+++` metadata blocks, footnotes, tasklists, math, GFM blockquote alerts (`[!NOTE]` etc.), `ENABLE_WIKILINKS` ("Obsidian-style Wikilinks"), `==highlight==`, container extensions ([lib.rs Options](https://github.com/pulldown-cmark/pulldown-cmark/blob/master/pulldown-cmark/src/lib.rs)). 220M total downloads ([crates.io](https://crates.io/crates/pulldown-cmark)). Still 0.x.
- **comrak**: reached 1.0.0 on 2026-11-17 ([releases](https://github.com/kivikakk/comrak/releases/tag/v1.0.0)), now 1.2.0. Passes 670/670 GFM spec tests and follows cmark-gfm closely ([README](https://github.com/kivikakk/comrak)). Options include `front_matter_delimiter`, wikilinks (title before or after pipe, `wikilinks_ignore_embeds`), alerts, math, highlight, `sourcepos` ([options.rs](https://github.com/kivikakk/comrak/blob/main/src/parser/options.rs)). AST nodes live in an arena ([README](https://github.com/kivikakk/comrak)). License is BSD-2-Clause ([COPYING](https://github.com/kivikakk/comrak/blob/main/COPYING)): permissive and compatible with shipping an MIT/Apache-2.0 app, but its copyright notice must be reproduced in binary distributions.
- **markdown-rs**: 1.0.0 released 2025-04-23 and no push since ([crates.io](https://crates.io/crates/markdown), [GitHub](https://github.com/wooorm/markdown-rs)); 107 open issues. Activity has stopped for 19 months.
- No author-published head-to-head speed benchmark between pulldown-cmark and comrak was found in either README. Expect a streaming parser to allocate less than an arena AST (**Estimate**), but at 20k notes parsing happens at index time, not per keystroke, so this mostly affects first-index time.
- Building our own Markdown parser: no. Splitting passages by heading only needs heading events with byte offsets, which both main crates give. Obsidian-specific syntax not covered by either (block references `^id`, `%%comments%%`, embeds `![[...]]` beyond comrak's ignore flag) would need a thin pre- or post-pass (**Estimate**).

---

## 5. License summary

All against shipping the app as MIT or Apache-2.0.

| Component | License | Compatible? |
|---|---|---|
| tantivy, bm25, probly-search, arroy, hannoy, pulldown-cmark, markdown-rs, model2vec-rs, diskann | MIT | Yes |
| hnsw_rs, instant-distance, candle, ort, tract, burn, roaring | MIT OR Apache-2.0 | Yes |
| SeekStorm, usearch, simsimd, fastembed, tokenizers, lancedb | Apache-2.0 | Yes (Apache-2.0 NOTICE handling applies) |
| comrak | BSD-2-Clause | Yes, keep its notice |
| fst | Unlicense/MIT | Yes |
| sqlite-vec | MIT/Apache-2.0 | Yes |
| SQLite | public domain | Yes |
| LMDB (via heed/lmdb-master-sys) | crate listed as Apache-2.0 on crates.io | Yes per crates.io metadata |
| ONNX Runtime (C++ under ort) | **Not verified**: `github.com/microsoft/onnxruntime` returned 404 on 2026-11-26; it has historically been MIT | Check before shipping |

Sources are the crates.io pages linked in each section. Two repos (hnsw_rs, tract) show NOASSERTION on GitHub because of dual license files; their crates.io metadata is MIT OR Apache-2.0. Model weights have their own licenses and belong to the Embedding presets ticket.

---

## 6. Trade-offs for the Index design ticket

No decision here; these are the axes the facts above line up on.

- **Pure Rust versus C/C++ inside.** Pure Rust today: tantivy (with zstd off), bm25, hnsw_rs, own flat scan, candle (CPU), tract, model2vec-rs (with `fancy-regex`), pulldown-cmark, comrak. C/C++ inside: SQLite/FTS5, sqlite-vec, LMDB (arroy, hannoy), usearch, simsimd, ort (ONNX Runtime).
- **Cold open.** Mmap-based formats (tantivy, LMDB-backed arroy/hannoy, a flat vector file) open in roughly constant time; in-memory structures that deserialize (bm25 engine, hnsw_rs graph) scale with corpus size. tantivy claims under 10 ms startup ([README](https://github.com/quickwit-oss/tantivy#features)); model2vec-rs claims 30 ms model load ([README](https://github.com/MinishLab/model2vec-rs#performance)). Neither was measured here on a vault.
- **Flat scan is enough at 20k notes.** Measured 2-5 ms with 8 threads over 100k vectors at 256-384 dims. At 100k notes it needs quantization (int8 or binary first pass) or an ANN index to stay inside a frame.
- **One engine or two.** SeekStorm is the only option found that does lexical, vector, Model2Vec inference and hybrid fusion in one crate, but has small adoption. Every other path pairs a word index with a separate vector store and fuses results ourselves.
- **Stability.** 1.0+: comrak, markdown-rs (stalled), usearch 2.x, SeekStorm 5.x, fastembed 7.x. 0.x with regular breaking changes: tantivy, candle, pulldown-cmark, hnsw_rs, arroy, hannoy, tract. ort 2.0 has been a release candidate since March 2024.
- **Ruled out by maintenance:** instant-distance (archived), probly-search (no release since 2024-07), markdown-rs (no push since 2025-04), sqlite-vec is slowing (no release since 2026-05).

---

## Appendix A: flat-scan micro-benchmark

- Machine: 13th Gen Intel Core i5-13500H, 16 hardware threads, Arch-based Linux, rustc 1.98.1, `-C opt-level=3 -C target-cpu=native`.
- Data: random vectors held in a `Vec` (warm RAM, not mmapped). f32 dot product with 8 accumulators, int8 dot with 16 `i32` accumulators, binary Hamming with `count_ones` over `u64` words. Multithreaded runs split rows across `std::thread::scope` threads and include spawn cost.
- Median of 15 runs. No top-k selection. No hand-written SIMD intrinsics; the compiler auto-vectorizes.
- These are numbers from one laptop and say nothing about Apple silicon or older CPUs. The source files were kept outside the repo in the session scratchpad and are not part of the project.
