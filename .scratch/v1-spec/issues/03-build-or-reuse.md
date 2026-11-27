# Build or reuse: word index, vector index, embedding runtime

Type: research
Status: resolved

## Question

For each building block (the word index, the vector index, the embedding model runtime, the Markdown parser), what are the credible pure-Rust options, how mature are they, and what would building our own cost? Cover tantivy and lighter alternatives, flat scan versus HNSW or IVF crates, candle versus ort versus model2vec-rs, and pulldown-cmark versus comrak. Report facts and trade-offs; the decision belongs to Index design.

## Answer

Findings: [research/build-or-reuse.md](../research/build-or-reuse.md)

- Word index: tantivy 0.27 (MIT, active, mmap, claims <10 ms startup, has phrase-prefix and fuzzy-prefix queries and snippets) is the mature option; lighter crates are in-memory only (bm25) or unmaintained (probly-search). A home-grown index on `fst` + `roaring` is an estimated 2-4 weeks for a usable version.
- Vector index: a flat scan was measured at 2-5 ms with 8 threads over 100k vectors (256-384 dims), so it fits a frame at 20k notes. At 100k notes (~500k passages) f32 does not fit; int8 is ~7-10 ms on 8 threads and a binary first pass ~2-3 ms single-threaded.
- ANN crates: hnsw_rs is pure Rust but deserializes its graph on load; hannoy/arroy are mmap-based but bring LMDB (C); usearch and sqlite-vec are C/C++; instant-distance is archived.
- Embedding runtime: model2vec-rs (MIT, static embeddings, author-reported 30 ms model load) and candle (pure Rust on CPU, mmapped safetensors) fit the all-Rust note; ort wraps C++ ONNX Runtime and 2.0 has been in RC since March 2024; tract is a pure-Rust ONNX path.
- Markdown: pulldown-cmark (MIT, pull parser, byte offsets, wikilinks, YAML front matter) and comrak (BSD-2-Clause, now 1.x, AST with sourcepos, richer wikilink options) both cover passage splitting; markdown-rs has stalled.
- All options are license-compatible with MIT/Apache-2.0; comrak's BSD-2 notice must be carried. No decision made here; trade-offs are in section 6 of the findings.
