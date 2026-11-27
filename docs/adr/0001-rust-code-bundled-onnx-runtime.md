# All our code is Rust; ONNX Runtime is the one bundled exception

The app is written entirely in Rust, and the default path (static embeddings, word index, vector index, UI) has no C or C++ in it. Transformer embedding presets are the exception: they run on ONNX Runtime, a C++ library shipped next to the binary and loaded only when such a preset is on. Pure-Rust candle runs small encoders about 8 times slower, which would push indexing a 100k-note vault from hours to more than a day.

## Considered Options

- Strictly Rust everywhere, with transformer presets on candle: rejected for indexing time.
- C libraries wherever they help (zstd, LMDB-backed ANN): rejected; the default path stays pure Rust.
