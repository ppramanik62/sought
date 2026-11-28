# Glossary of AI and search terms

A learning aid for the terms that come up in this project's tickets, ADRs and research. It explains general concepts in plain words and points to where each one mattered here. It is not the project's domain language: for words like vault, note and passage, see [CONTEXT.md](../CONTEXT.md).

Entries are grouped by theme, then listed in the order you'd meet them. "Here" says where the term came up. Ticket numbers refer to `.scratch/v1-spec/issues/`.

## Models and text

**Model**
A program whose behavior comes from numbers (parameters) learned from data, not from rules someone wrote. Here: the embedding model that turns text into vectors.

**Parameters**
The learned numbers inside a model. "8M" or "97M" means 8 million or 97 million of them. More parameters usually means better quality, more memory and slower runs. Here: blink-8M has 7.68M; the multilingual candidates have 64M to 97M.

**Token**
A piece of text the model reads as one unit: a word, part of a word, or a punctuation mark. "unhappiness" might be three tokens. Models have a fixed vocabulary of tokens, such as 30,000 for blink-8M.

**Tokenizer**
The step that splits text into tokens and maps each to an ID. It is not the same as the word-index's term splitting (see Stemming), which is our own code.

**Vector**
A list of numbers. In search, a vector stands for a piece of text so that texts with similar meaning get vectors that are close together.

**Dimension**
How many numbers a vector has. blink-8M uses 256. More dimensions can hold more detail and cost more memory.

**Embedding**
The vector a model produces for a piece of text. "Embedding" is also the verb: to embed a passage. Here: every passage and every query is embedded, and meaning search compares those vectors.

**Embedding model / embedding preset**
The model that produces embeddings. Here, "embedding preset" is the project's word for the one the user picks in Settings (see CONTEXT.md).

**Cosine similarity**
A score for how close two vectors point, from -1 to 1. Higher means more similar in meaning according to the model. Here: the meaning-search score.

**Semantic search / meaning search**
Finding text by meaning, using embeddings, instead of by shared words. Here: "meaning search" in the UI, as opposed to word search.

**Static embedding model**
A model that is just a table with one vector per token. A text's embedding is the average of its tokens' vectors (mean pooling). It reads words without their context, so "bank" has the same vector in "river bank" and "bank loan". Very fast and tiny, weaker on quality. Here: blink-8M, the v1 default; made with the model2vec method. See ticket 04, ADR for the index in 07.

**Mean pooling**
Averaging many vectors into one. How a static model, and many transformers, turn a sequence of token vectors into one text vector.

**Transformer**
The kind of neural network behind modern language models. It lets each token look at all the others (attention) over many layers, so the same word gets different vectors in different sentences. Much better at meaning, much slower and heavier than a static model. Here: the optional "balanced" preset class, such as arctic-embed-xs. See tickets 04 and 08.

**Attention**
The mechanism that lets a transformer weigh other tokens when reading each one. It is why transformers capture context and why they cost more as text gets longer.

**Encoder / bi-encoder**
A transformer that turns text into a vector. A bi-encoder embeds the query and each passage separately, so passage vectors can be computed once and stored. All embedding presets here are bi-encoders.

**Cross-encoder / reranker**
A transformer that reads the query and one passage together and outputs a relevance score. More accurate than a bi-encoder, but it must run per query and per candidate, so it is used only on a short list. Here: not in v1; a possible later step.

**Fine-tuning**
Training an existing model further on your own data. Here: not planned; we use models as published.

**Distillation**
Training a small model to imitate a big one. How static models like blink are made from larger transformers.

**LLM (large language model)**
A transformer, usually billions of parameters, that generates text. Here: v1 has none. The answer card is extractive on purpose, and generation is out of scope for v1.

**Generative vs extractive**
Generative output is new text a model writes, and it can be wrong in ways that read fluently (a hallucination). Extractive output is text copied from the source. Here: the answer card quotes sentences from notes and links back to them.

**Prompt**
The text an LLM is given. Not used in v1. Some embedding models do use a short "query prefix" that the model card says to add to queries; arctic-embed-xs does.

**Multilingual model**
A model trained on many languages. Here: out of scope for v1, which is English only.

**Matryoshka (MRL)**
A way of training embeddings so the first N dimensions are still a usable embedding. Lets you store shorter vectors with a small quality loss. Here: mentioned in the embedding research as an option of the sentence-transformers static models.

## Running models

**Inference**
Running a trained model to get an output, as opposed to training it. Everything this app does with models is inference.

**Latency**
How long one request takes, such as one query. Here: the target is results within one frame per keystroke.

**Throughput**
How many items are processed per second, such as passages embedded per second. Here: the real constraint for large vaults. blink-8M embeds hundreds of thousands per second; arctic-embed-xs about 20 to 24 on a 16-core CPU.

**CPU vs GPU**
A CPU is the general processor every computer has. A GPU is a graphics processor that runs the same math on many items at once, which suits transformers. Here: the app must work on CPU; a GPU would be optional.

**CUDA**
NVIDIA's toolkit for running programs on its GPUs. Here: it can't ship inside a self-contained binary, so it is not planned for v1.

**Quantization**
Storing numbers with fewer bits to save memory and time, at a small quality cost. int8 uses 1 byte per number instead of 4 for 32-bit floats (f32), so vectors take a quarter of the space. Here: vectors are stored as int8 and the top 100 are rescored at full precision (ticket 07).

**Binary quantization**
The extreme form: 1 bit per dimension, so comparing vectors becomes counting differing bits (Hamming distance). Very fast, rougher. Here: the first pass for vaults above about 200k passages.

**Memory-mapped file (mmap)**
A file the operating system lets a program read as if it were memory, loading pieces only when touched. Here: how index segments open instantly at launch.

**ONNX**
A standard file format for trained models, so a model made in PyTorch can run elsewhere.

**ONNX Runtime (ORT)**
Microsoft's library that runs ONNX models on CPU or GPU without Python. It is written in C++. Here: the way a Rust app would run a transformer; it is why ADR 0001 says it ships as a bundled library used only by transformer presets, and why v1's default path avoids it.

**candle, model2vec-rs**
Rust libraries. candle runs neural networks in pure Rust. model2vec-rs loads and runs static models. Here: the pure-Rust options in ticket 03.

**Safetensors**
A simple, safe file format for model weights (unlike Python pickle files, it can't run code on load). The format blink models ship in.

## Search: words

**Word search / lexical search / keyword search**
Finding text that contains the query's words. Exact, explainable, and blind to synonyms. Here: one half of the app.

**Inverted index**
The core word-search data structure: for each term, a list of the passages that contain it. Searching means looking up the query's terms, not scanning every note. Here: our own, on `fst` and `roaring` (ADR 0002).

**Postings (posting list)**
That list of passages for one term, often with how many times it occurs. Stored compactly as a roaring bitmap here.

**fst**
A Rust library for a compact, sorted dictionary of terms (a finite state transducer). Lets us look up a term, or all terms with a prefix, fast and in little memory.

**Roaring bitmap**
A compressed set of integers that is fast to combine. Used to store which passages contain a term.

**TF-IDF**
The idea behind word scoring: a term counts more when it appears often in a passage (term frequency, TF) and less when it appears in many passages (inverse document frequency, IDF), because common words tell you little.

**BM25**
The standard improved TF-IDF formula for ranking. It saturates repeated terms and compensates for passage length. Two knobs: k1 (how fast repeats stop counting; we used 1.2) and b (how much to penalize length; we used 0.75). Here: the word-search ranking and the baseline every other method is compared with (ticket 06).

**BM25F / field weights (boosts)**
BM25 over several fields (title, path, headings, body) with a weight per field. A match in the title counts more than one in the body. Here: title x3, folder path x2, aliases x3, body x1 (ticket 08).

**Stemming**
Cutting words to a common root so "archived" and "archive" match. Snowball is a well-known family of stemmers. Here: English Snowball plus exact forms kept (ticket 07).

**Stop words**
Very common words ("the", "of") that some systems ignore. Here: no stop-word list in the word index; BM25's weighting already discounts them. The evaluation checker does use a list, to decide whether two texts share content words.

**Prefix match**
Treating the last, half-typed word as a start of a word, so "kube" finds "kubernetes". Here: the last typed word only.

**Fuzzy match / edit distance**
Allowing typos. The edit distance is how many single-character changes separate two words. Here: words of 5 or more letters tolerate one edit.

**Vocabulary mismatch**
The core weakness of word search: you ask with different words than the note uses. Here: the "no-overlap" queries in the evaluation set measure exactly this.

## Search: combining and scaling

**Hybrid search**
Using both word search and meaning search and merging them. Here: the v1 design.

**Reciprocal rank fusion (RRF)**
A way to merge ranked lists using only positions: each list gives an item 1/(k + position), and the scores add up. It needs no score scaling, and a small k favors items near the top of either list. Here: the v1 blend with k=10 (ticket 08).

**Score normalization**
Rescaling scores from different systems to a common range before adding them. BM25 scores and cosine scores are on different scales, which is why mixing them is fiddly. Min-max normalization maps a list to 0..1. Here: tried and found no better than RRF.

**Candidate generation and re-scoring**
Retrieving a short list cheaply, then scoring only that list more carefully. Here: the top 100 per side are fused; the int8 top 100 are rescored at full precision.

**Flat scan (brute force)**
Comparing the query vector with every stored vector. Exact and simple; fast enough for tens of thousands of passages. Here: v1's approach, with int8 vectors.

**ANN (approximate nearest neighbors) and HNSW**
Index structures that find close vectors without checking all of them, trading a little accuracy for speed on large collections. HNSW builds a layered graph of neighbors. Here: out of scope for v1 (ticket 07) because pure-Rust options are thin and a flat scan covers the targets.

**Nearest neighbours**
The stored vectors closest to a given vector, usually by cosine similarity. "Find related" is a nearest-neighbour lookup with a passage's own vector as the query. Here: the meaning side of the reader margin (ticket 15).

**Dimensionality reduction (PCA, t-SNE, UMAP)**
Squeezing many-dimensional vectors down to two so they can be drawn as dots on a map. PCA keeps the directions with the most spread and is fast but blurs local detail. t-SNE and UMAP try to keep each point's close neighbours close, at the cost of distorting distances between far-apart groups, and they give a different picture on every run. Here: tried for the map of meaning; even the best (t-SNE) kept under half of each note's real neighbours. See ticket 18.

**Neighbour preservation**
How much of a point's true neighbourhood survives a projection: the share of its k nearest neighbours in the full vectors that are still among its k nearest on the 2D map. 1.0 means the map is faithful; low values mean dots that look close aren't. Here: 0.32 to 0.47 for t-SNE, which is why the map was cut. See ticket 18.

**k-means clustering**
Splitting points into k groups by repeatedly assigning each point to the nearest group centre and moving the centres. Here: used in the map prototype to put labels on regions. See ticket 18.

**More like this**
Using a document as a word-search query by picking its most distinctive terms, usually the ones with the highest IDF, instead of every word. Here: the margin's word side uses a passage's 12 rarest terms (ticket 15).

**Similarity cut-off (threshold)**
A minimum score below which a result is dropped, so a list can honestly come back empty. It must apply to a raw score, since rank-based fusion like RRF has no notion of "how close". Here: the answer card (ticket 08) and the reader margin (ticket 15), both set by measurement.

**Chunking**
Splitting long text into pieces before indexing. This project's word for it is "passage" (see CONTEXT.md), split at headings first.

**RAG (retrieval-augmented generation)**
Giving an LLM retrieved passages so it can answer from them. Here: v1 does only the retrieval half and shows quoted sentences; the generation half is after v1.

**Near-duplicates**
Items that are almost the same, so they crowd out the results. Here: tldr pages for the same command on several platforms.

**Segment and manifest**
A segment is one immutable piece of the index, written once for a batch of notes and never changed after. The manifest is a small file listing which segments are live. Search reads only what the manifest lists, so a new segment goes live the moment the manifest is swapped in. Here: why search works during the first build and why quitting mid-build loses nothing. See ticket 07, ADR 0003, ticket 14.

**Incremental indexing**
Updating an index by adding only what changed, instead of rebuilding it. Here: launch rescans and the first build picking up where it stopped. See tickets 07 and 14.

## Measuring quality

**Benchmark**
A fixed set of tasks with known right answers used to compare systems. Here: our evaluation set for our use case; MTEB and BEIR are public ones for embedding models.

**MTEB, BEIR**
Public benchmarks for embedding models. BEIR is a collection of retrieval tasks; MTEB covers many tasks, retrieval among them. Scores from different table versions (MTEB v1 vs v2) can't be compared with each other. "Decontaminated" means test data the model might have seen in training was removed.

**Ground truth / labels / relevance judgments**
The answers a person decided are correct. Here: each query in the evaluation set lists notes with grade 2 (should rank first) or 1 (acceptable).

**Relevance grades**
More than right/wrong: here 2 = best answer, 1 = acceptable. Lets metrics like nDCG reward finding the best answer first.

**Recall@k (R@k)**
The share of queries whose right answer appears in the top k results. R@10 = in the top 10. Here: we mostly use R@1 and R@10.

**Precision@k**
The share of the top k results that are relevant. We use it less because most queries have one right note.

**MRR (mean reciprocal rank)**
Average of 1/rank of the first right answer: rank 1 gives 1, rank 2 gives 0.5, rank 10 gives 0.1. Rewards putting the answer high.

**nDCG@10**
Normalized discounted cumulative gain: sums the grades of the top 10 results, discounting lower positions, divided by the best possible ordering, so 1.0 is perfect. Handles several right answers and grades. Here: our main single number.

**Baseline**
The simple method you must beat. Here: BM25 over whole notes.

**Overfitting and held-out data**
Tuning settings until they score well on your test queries tells you little about new queries. Held-out data is what you didn't tune on. Here: leave-one-vault-out tuning, where settings are chosen on two vaults and scored on the third.

**Leave-one-out validation**
Repeating that rotation so each part is held out once.

**No-overlap / paraphrase / keyword queries**
The three query kinds in our set: keyword uses the note's own words; paraphrase is how a person would ask; no-overlap shares no content word with its answer, so only meaning search can find it.

**Noise**
Differences too small, given how few queries we have, to tell from chance. Here: arctic's +0.016 nDCG@10 gain was judged to be inside it.

**Throughput vs quality trade-off**
The recurring pattern: static embeddings are about 1000x faster and weaker; transformers are better and slow to index. Here: the reason v1 ships static only.

## Building and testing

**Test seam**
A boundary in the code where a test can drive the program and watch the result without reaching inside. One high seam is best, because tests there survive refactors underneath. Here: the engine library is the main seam, plus the headless app state and the install command. See `.scratch/v1-spec/spec.md`.

**Headless**
Running without drawing a window. A headless app state takes the same events the UI would send (keys, results, file changes) and produces what the screen should show, so tests can check it without a GPU. Here: all non-drawing UI behaviour lives in one headless app state.

**Fixture**
A small, fixed piece of test data written for a test. Here: tiny folders of hand-written Markdown that each test builds into a real index.

**Deterministic simulation**
A test that replays a seeded random sequence of events (edits, syncs, crashes), so any failure can be reproduced exactly from its seed. Here: after a random run of edits and simulated crashes, search must give the same results as a fresh build of the same files.

**Hot path**
The code that runs most often or most urgently, where every microsecond shows. Here: what runs on each keystroke (word lookup, vector scan, fusion), the related lookup and the note finder. These must not allocate memory after startup. See the spec's "Engineering constraints".

**Global allocator (panicking)**
Rust lets a program replace the function that hands out heap memory. A test can install one that crashes on any allocation after startup, which proves a hot path reuses its buffers instead of allocating new ones.

**Evaluation gate**
A check that fails the build when quality drops below a set target. Here: an xtask that scores ranking on the three evaluation vaults against ticket 08's held-out targets.

**Cargo workspace**
Several Rust packages (crates) in one repository that share one `Cargo.lock`, one `target/` build folder and settings such as lints and the release profile. Here: the engine library, the `sought` app and the xtask (ticket 19).

**Lint (clippy)**
An automatic check that flags code that compiles but is risky or against a rule, such as `unwrap()` or a silent `as` cast. Clippy is Rust's lint tool. CI treats every lint warning as an error, so a rule in the design standards that a lint can check is checked on every change. Here: the workspace `[lints]` table and `clippy.toml` (ticket 19).

**Toolchain pin**
Fixing the exact Rust compiler version in `rust-toolchain.toml`, so every machine and CI build with the same compiler and see the same lints. Here: Rust 1.98.1 (ticket 19).

**Lockfile (`Cargo.lock`)**
The file that records the exact version of every dependency, direct or indirect. Committing it means a build next year uses the same code as today's. Here: committed from ticket 19 on.

**xtask**
A small Rust program inside the repo that does chores scripts would usually do, run as `cargo xtask <task>`. It works the same on every machine and gets the compiler's checks. Here: `cargo xtask ci`, `glibc-floor` and `licences` (ticket 19), later the evaluation gate.

**cargo deny**
A tool that checks the dependency tree against rules: only allowed licences, no crates with known security advisories, no unknown download sources. Here: `deny.toml`, run in CI (ticket 19).

## Shipping a Linux app

**glibc floor**
glibc is the C library almost every Linux program links against. A binary built against a newer glibc refuses to start on an older one, so you build against the oldest version you want to support. Here: 2.35 (Ubuntu 22.04). See ticket 11.

**XDG folders**
The freedesktop.org convention for where apps keep config (`~/.config`), data (`~/.local/share`) and cache (`~/.cache`). Here: config.toml and the per-vault indexes. See tickets 07, 09.

**inotify**
The Linux kernel's way of telling a program that files changed, without rescanning. Each watched folder uses one "watch", and there is a per-user limit. Here: how an open app notices edited notes. See ticket 07.

**First frame / window mapped**
The first frame is the first complete picture the app draws. A window is "mapped" when the compositor (on Wayland, Hyprland or GNOME's Mutter) actually shows it, a few ms later. Here: the 200 ms launch target is measured to the window being mapped. See ticket 17.

**Page cache, cold and warm launch**
Linux keeps recently read files in spare memory (the page cache), so a second read comes from RAM instead of disk. A warm launch finds the app's binary and files already there; a cold launch, such as the first after a reboot, reads them from disk. Here: cold adds 20 to 30 ms to launch. See ticket 17.

**GPU adapter and Vulkan driver**
An adapter is one way to reach a graphics card: a card plus an API such as Vulkan or OpenGL. Each card's Vulkan support comes from a driver the Vulkan loader finds through a small JSON file (an ICD). Before drawing anything, a GPU app picks an adapter, and asking every driver costs time. Here: GPUI probes them all at launch, about 115 ms. See ticket 17.

**Hybrid graphics**
A laptop with a power-saving integrated GPU (here Intel) and a faster discrete one (here NVIDIA). The desktop usually runs on the integrated one. Here: probing the NVIDIA driver costs about 55 ms at every launch even though the Intel GPU is used. See ticket 17.

**Shader cache**
Shaders are small programs that run on the GPU. The driver compiles them on first use and keeps the result on disk (Mesa: `~/.cache/mesa_shader_cache`). Here: the first launch, or the first after a driver update, compiles them and takes about 110 ms longer. See tickets 02 and 17.

**Settings portal and colour scheme**
A desktop service on D-Bus that tells apps system settings such as light or dark (`org.freedesktop.appearance color-scheme`: 1 is dark, 2 is light, 0 is no preference). Here: Sought asks it once before opening the window, because GPUI learns it too late and would flash the wrong theme. See ticket 17.

**Flatpak, sandbox and portals**
Flatpak runs an app in a sandbox that sees only what it's granted. Portals are system dialogs (folder picker, open-URI) through which a sandboxed app asks for access. Here: why Flathub waits until after v1. See ticket 11. Outside Flatpak, Sought still uses the folder-picker portal, which needs a backend package (`xdg-desktop-portal-gtk`, `-gnome` or KDE's); without one, first run falls back to a typed path. See ticket 14.

**SHA-256 check**
Comparing a download's SHA-256 hash with a published value, so a corrupted or swapped file is rejected. Here: the installer and the self-update. See ticket 11.

**Permissive licence (MIT, Apache-2.0)**
A licence that lets anyone use, change and redistribute the code, including in closed-source products, as long as they keep the copyright notice. MIT is a few lines. Apache-2.0 is longer and adds an explicit patent grant: contributors promise not to sue users over patents covering their contributions. Contrast copyleft licences such as GPL, which require derived work to stay open. Here: why Slint was ruled out (ticket 02) and what ticket 19 asks the user to pick.

**Dual licensing (MIT OR Apache-2.0)**
Offering the same code under two licences and letting each user pick the one that suits them. Most Rust crates, and Rust itself, use `MIT OR Apache-2.0`: Apache's patent grant for those who want it, MIT's short text for projects that can't take Apache (GPLv2 is incompatible with it). It costs two licence files and one line in `Cargo.toml`. Here: the suggested choice for ticket 19.

**Weak copyleft (MPL-2.0)**
A licence that keeps only its own files open: if you change an MPL file you must share that file's changes, but the rest of your program can use any licence. Contrast GPL, which covers the whole program. Here: one crate in GPUI's tree, `option-ext`, is MPL-2.0. Shipping it unchanged with its licence text is allowed (ticket 19).

**Third-party licence list**
A file shipped with an app that names every library compiled into it and includes their licence texts, which most open-source licences require. Here: `THIRD-PARTY-LICENSES.md`, made by `cargo xtask licences` (ticket 19).
