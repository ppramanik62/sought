# Index design

Type: grilling
Status: resolved
Blocked by: 03, 04

## Question

How is the index built and kept? Decide build versus reuse for each block, how notes are split into passages, the on-disk layout of the word index and the vector index, how both stay in sync when a note changes or the app crashes mid-update, how the index opens fast on a cold start, and at what vault size the vector index switches from a flat scan to an approximate one.

## Answer

Resolved by grilling with the user on 2026-11-26. ADRs: [0001](../../../docs/adr/0001-rust-code-bundled-onnx-runtime.md), [0002](../../../docs/adr/0002-own-word-index.md), [0003](../../../docs/adr/0003-shared-segments-atomic-manifest.md).

1. **Rust rule.** All our code is Rust. ONNX Runtime ships as a bundled library used only by transformer presets; the default path is pure Rust.
2. **Word index.** Our own, on `fst` (term dictionary) and `roaring` (postings). tantivy is the fallback if ours misses the evaluation set or the targets.
3. **Passages.** One per heading section; long sections split at paragraph breaks with a cap of about 200 words (to tune); short sections merge into the next under the same parent. Every passage carries its note title and heading path. Frontmatter is stored as filterable fields, not embedded. Code blocks are indexed for words only.
4. **Location.** One index per vault in `$XDG_DATA_HOME/<app>/vaults/<vault-id>/`, never inside the vault. Vault ID is path plus a random suffix kept in config, so a moved vault can be reconnected.
5. **Meaning search.** blink-8M (static) is the default and only English preset in v1, one global setting. A transformer preset ships only if Ranking and why-it-matched shows on the evaluation set that it clearly beats static plus the word index.
6. **Sync and crash safety.** Each batch of changed notes is one segment holding postings and vectors together. A manifest lists live segments and deleted passages; commit = write and flush files, then atomic rename of the manifest. Stray files are cleaned on launch; a background thread merges small segments.
7. **Change detection.** On launch compare path, mtime and size; hash differing notes, skip unchanged hashes, and treat a matching hash at a new path as a rename (passages reused). While open, inotify via `notify`, committed every ~300 ms; if the watch limit runs out, rescan on window focus and say so in Settings.
8. **Vectors.** Flat scan over int8 vectors, full-precision re-scoring of the top 100, all memory-mapped. A binary first pass turns on above about 200k passages. No ANN index in v1.
9. **Terms.** Lowercase, Unicode-normalize, fold diacritics; split on Unicode word boundaries and split code identifiers into parts. English Snowball stemming with exact forms kept too. Last typed word matches as a prefix. Words of 5+ letters tolerate one edit. No stop-word list.
