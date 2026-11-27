# Map: Vault search v1 spec

Label: wayfinder:map

## Destination

A v1 spec ready for `/to-spec` and `/to-tickets`, with the visual direction, UI toolkit, index design, ranking and embedding presets decided.

## Notes

- Planning only. Tickets produce decisions; prototypes are throwaway. Building starts from the spec.
- Use the vocabulary in `CONTEXT.md` (vault, note, passage). Record hard-to-reverse decisions as ADRs in `docs/adr/` through the `domain-modeling` skill.
- Skills: grilling tickets call `grilling` and `domain-modeling`; prototype tickets call `prototype`; research tickets call `research` and write findings to `.scratch/v1-spec/research/<name>.md`.
- Public, open-source app (MIT or Apache-2.0). Original UI, not modeled on any named app. Settings wherever people expect a choice.
- Everything in Rust, local only. Installable app opened from the OS launcher. No global hotkey, no background process, no network except a model download the user approves.
- Strictly read-only: never writes to a vault. "Open" hands the note to Obsidian or another editor.
- Audience: Obsidian users first, but nothing may assume a vault's structure. Discover frontmatter keys, headings, links and tags; ignore what isn't there.
- Platform: Linux only. No packaging constraint beyond being a normal installable Linux app. File types: Markdown only. Language: English only.
- v1 surfaces: search with passage results, why-it-matched marks, an extractive answer card, and the reader with related passages in the margin. Two use cases: search first, and reading any file in a vault from a file tree (see [File browsing](issues/13-file-browsing.md)).
- Targets: results update within one frame per keystroke at 20k notes, usable at 100k notes, window visible in under 200 ms from launch.

## Decisions so far

- [Packaging on Linux and macOS](issues/05-packaging.md): superseded by the decision to ship Linux only as a single executable (see the ticket's amendment). Still useful from it: no AppImage, XDG data folders, and download the model on first run with a pinned hash unless it is small enough to embed. Findings: [packaging.md](research/packaging.md).
- [Build or reuse: word index, vector index, embedding runtime](issues/03-build-or-reuse.md): all options are MIT/Apache-compatible. Word index: tantivy is the mature reuse (pure Rust with zstd off); building our own is ~2 to 4 weeks (estimate). Vectors: a flat scan fits a frame at 20k notes (2 to 5 ms measured locally); 100k notes needs int8 or binary prefilter or ANN, and pure-Rust ANN is thin (hnsw_rs loads its graph into memory). Embeddings: model2vec-rs or candle; ort drags in C++. Markdown: pulldown-cmark (has wikilinks) or comrak 1.0. Findings: [build-or-reuse.md](research/build-or-reuse.md).
- [Embedding model presets](issues/04-embedding-presets.md): fast = static blink-8M (MIT, ~10 µs/query, embeddable, 36 MB binary, all Rust, weaker quality); balanced = a 22 to 33M English encoder (4 to 8 ms/query on CPU, but needs ONNX Runtime in C++ and indexes only 20 to 56 passages/s); multilingual = granite-embedding-97m-multilingual-r2 or bekko-a8m, blink-multilingual-64M as static fallback. CUDA can't ship in a self-contained binary. CPU indexing time, not query speed, is the real constraint. Findings: [embedding-presets.md](research/embedding-presets.md).
- [Single-executable Linux release](issues/10-single-executable.md): the single-file constraint was later dropped (see its amendment); kept as reference. One dynamically linked glibc binary (static musl can't load GPU drivers), floor glibc 2.35 built in an ubuntu:22.04 container with a CI check; blink-8M embedded at no launch cost; launcher entry only via an explicit install command, with `--uninstall`; opt-in daily update check. ONNX Runtime's prebuilt library needs glibc 2.38, so the balanced preset would ship it in its download or build it from source. Findings: [single-executable.md](research/single-executable.md).
- [Index design](issues/07-index-design.md): our own word index (fst + roaring) and int8 flat vector scan share immutable segments behind an atomically renamed manifest; one index per vault outside it; heading-based passages; blink-8M static is the only v1 preset unless the evaluation set justifies a transformer; launch rescan with content hashes plus inotify. ADRs 0001 to 0003.
- [Evaluation set from public vaults](issues/06-evaluation-set.md): three pinned public vaults (de-wiki CC0 Obsidian with frontmatter, blue-book CC0 plain folders 1M words, tldr CC-BY-4.0 7.7k short notes) and 105 graded queries, 31 of them no-overlap. `eval/check.py` validates the labels and gives a BM25 floor: no-overlap R@10 is 0.00, paraphrase 0.83 to 0.92. Unblocks Ranking (08). Set: [eval/](eval/README.md).
- [Ranking and why-it-matched](issues/08-ranking.md): one row per note; BM25 over passages (title x3, path x2, aliases x3) fused with blink-8M by reciprocal rank fusion (k=10); sentence-level meaning highlights feed the why marks and an extractive answer card; no transformer preset in v1 (arctic-xs gains 0.016 nDCG@10, inside the noise). v1 target: nDCG@10 above 0.600, keyword R@10 intact, no-overlap R@10 of at least 0.10, held out by vault. Measurements: [ranking-experiment.md](research/ranking-experiment.md).
- [Visual direction](issues/01-visual-directions.md): a split view, with the result list beside a reader that follows the selection. The answer card sits above the list and never pushes it while typing. The margin holds related passages and the note outline. A back/forward reading trail, type-anywhere search, and two screens below 900 px. Very clean look per `docs/ui-design.md` (Emil Kowalski approach, Radix grays, Inter 400/500, no animation on frequent actions). Prototype: [visual-directions/](prototypes/visual-directions/README.md).
- [UI toolkit](issues/02-ui-toolkit.md): GPUI (`gpui-pre` 0.3.14, pinned) with `gpui-base` and `gpui-component` 0.11. Twelve toolkits surveyed: Slint (no permissive licence), Iced (no screen reader), Freya (Skia is C++), Floem, Vizia, Dioxus and GTK/Qt ruled out. Against Makepad: GPUI's AT-SPI tree works, launch 132 to 159 ms (cold 883 ms), keystroke to view 1 ms, binary 42 MB stripped. Makepad: faster launch (55 to 74 ms) but its accessibility never registered here and typing could not be tested. Open: cold start against the 200 ms target, real Orca speech, map drawing. ADR 0004. Findings: [ui-toolkit-survey.md](research/ui-toolkit-survey.md).
- [Settings in v1](issues/09-settings.md): Settings replaces the reader pane (`Ctrl+,`), one TOML file applied instantly with no Save. Vaults (add through the portal, remove, reconnect, exclusions: hidden folders plus Obsidian's excluded files plus per-vault globs); no preset picker until a second preset; theme follows system; no accent, font or density choice; app zoom; code in system monospace; motion follow/reduce/full; Open per vault in Obsidian or the default `.md` app, falling back when `obsidian://` has no handler; rebuild index, launcher install, opt-in update check, About.
- [Release format](issues/11-release-format.md): tarball plus AUR `-bin` in v1, Flathub after v1; x86_64 only; app ID `io.github.<owner>.<Name>`; `--install`/`--uninstall` write the launcher entry; opt-in daily update check with hash-checked self-replace, hidden when the binary isn't user-writable; glibc floor 2.35 with a four-distro smoke test.
- [File browsing](issues/13-file-browsing.md): Markdown only. The left pane toggles `Files | Search` (`Ctrl+E`); the tree uses the index's exclusions, sorts folders first, lets the reader follow arrow keys, and adds to the reading trail. `Ctrl+P` is a fuzzy note finder over path, title and aliases. Launch reopens the last note, answering ticket 01's empty-reader concern. Embedded images render inline. `Ctrl+/` lists shortcuts. The left pane became 320 px at 13 px text with a 52 px top row (`docs/ui-design.md`).
- [Name](issues/12-name.md): **Sought**. Command `sought`, AUR `sought-bin`, app ID `io.github.ppramanik62.Sought`, data in `$XDG_DATA_HOME/sought/`. Most plain words were taken on crates.io; three rounds of checks are in the ticket.
- [First run](issues/14-first-run.md): the empty window lists Obsidian vaults found in `obsidian.json` beside "Choose a folder", with a path field when no portal backend exists. A counting scan refuses folders with no notes and warns above 100k. The tree and the most recently modified note appear at once; search runs on committed segments with a count, and results re-run only on a keystroke or when the build ends. Progress is one muted line, and quitting mid-build resumes. Launcher and update offers come one at a time at the foot of the left pane. No network unless updates are accepted.
- [Reader margins](issues/15-reader-margins.md): the margin follows the current passage at the reading line (arrival passage first, first passage for tree opens); blink-8M neighbours and a 12-rarest-term BM25 query, each with its own cut-off, fused by RRF, at most 5; same-note passages hidden, trail notes muted, no links; sticky Related above the outline, closest-sentence snippets, `Alt+R`; below 1180 px a side sheet (amends 01); lookups after 150 ms of stillness, off the UI thread, cached per passage; `Ctrl+\` and a Settings toggle hide it (amends 09).
- [Obsidian awareness](issues/16-obsidian-awareness.md): links resolve like Obsidian (path, then filename, nearest wins; `#heading` and `#^id` to passages) on click, with no stored link graph; click follows in the reader, `Ctrl+click` opens outside; note embeds as one-level quoted blocks, not indexed into the host; quiet callouts, grey highlights, hidden comments, Dataview as labelled code; `#tag` is a search filter over frontmatter and body tags; `[[alias]]` stays unresolved; links indexed as displayed text; `obsidian://open?path=` (amends 09); no gating on `.obsidian`, Markdown links treated alike; collapsed Properties row under the title.

## Not yet specified

Filed as tickets, in the order to take them:

- [Startup sequence](issues/17-startup-sequence.md): what appears first and whether 200 ms holds; built and measured in GPUI.
- [Map of meaning](issues/18-map-of-meaning.md): whether it earns its place, and if so where and how it's drawn.

## Out of scope

- Non-English vaults and multilingual embedding presets: after v1; v1 targets English only.
- An approximate (HNSW-style) vector index: after v1; a flat int8 scan with a binary first pass covers the targets. See [Index design](issues/07-index-design.md).
- Building static and transformer vectors side by side and switching when ready: after v1.
- macOS support: after v1; there is no Mac to test on, and signed releases cost $99 a year. See [Packaging on Linux and macOS](issues/05-packaging.md).
- Windows support: after v1; the Rust GPU UI toolkits are less mature there.
- PDF and plain-text indexing: after v1; PDF extraction is a project of its own.
- Text generation: after v1; the extractive answer card covers v1. Keep decisions compatible with adding it later.
- The time strip and the desk of pinned passages: after v1.
- Backlinks and a stored link graph (a "Linked" margin group): after v1. See [Obsidian awareness](issues/16-obsidian-awareness.md).
- Editing notes or writing anything into a vault: never.
- A global hotkey and a resident background process: it's an ordinary installable app.
