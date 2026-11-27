# Spec: Sought v1

Status: ready-for-agent

Built from the [v1 map](map.md) and its 18 resolved tickets in [issues/](issues/). Domain words (vault, note, passage, heading path, current passage, related passages, link, embed, frontmatter, embedding preset, index) are used as defined in [CONTEXT.md](../../CONTEXT.md). Decisions that are hard to reverse are in [docs/adr/](../../docs/adr/). Code follows [docs/design-standards.md](../../docs/design-standards.md); UI follows [docs/ui-design.md](../../docs/ui-design.md).

## Problem Statement

People who keep notes in folders of Markdown, most of them Obsidian users, can't find what they wrote. Obsidian's search and similar tools match exact words, so a note goes missing when the person remembers what it meant but not how it was phrased. Long notes make it worse, because a match on a whole note doesn't say which part answers the question. Existing meaning-search tools want an account, a cloud service, a language model, a plugin that writes into the vault, or a background process. Most also assume a vault's structure (a particular frontmatter layout, Obsidian's folder) and break on plain folders.

## Solution

Sought is a local, read-only desktop app for Linux. Each vault gets its own index outside the vault, and Sought searches the vault by words and by meaning together. Results come back as passages: the section of a note that matched, with marks showing why it matched and, when the evidence is strong, a short answer card quoting the closest sentences. A split view puts the result list beside a reader that follows the selection, and the reader's margin shows related passages from other notes for whatever is being read. A file tree and a fuzzy note finder let people read any note without searching. Links, embeds, tags, callouts and frontmatter render the way Obsidian users expect, but nothing assumes a vault came from Obsidian. Sought never writes to a vault, never runs in the background and never touches the network unless the user opts into update checks. The meaning model (blink-8M) is built into the binary.

## User Stories

### Getting started

1. As a new user, I want the empty window to list the Obsidian vaults already on my computer, so that I can start with one click.
2. As a new user with a plain folder of notes, I want a "Choose a folder" button that opens the system folder picker, so that Sought works without Obsidian.
3. As a user whose desktop has no folder-picker backend, I want a path field that accepts `~` and completes folders with Tab, plus one sentence naming the package I'm missing, so that I can still add a vault.
4. As a new user, I want vaults detected from Obsidian installed natively, as a Flatpak or as a Snap, so that detection works however I installed Obsidian.
5. As a new user, I want detected vaults sorted by when Obsidian last opened them, showing the folder name with its parent path muted, so that the vault I use most is on top.
6. As a new user, I want a folder with no Markdown notes refused with "No Markdown notes in this folder", so that I don't add the wrong folder by mistake.
7. As a new user picking a very large folder, I want to be told the note count and asked "Index anyway" or "Choose another folder" above 100k notes, so that I don't start a long build by accident.
8. As a new user, I want a running count while Sought looks through the folder, with a Cancel link, so that I know it's working.
9. As a new user, I want the tree and the most recently modified note to appear as soon as the folder scan ends, so that I can read while the index builds.
10. As a new user, I want to search while the index builds, with results that say "Searching 3,400 of 20,000 notes", so that I know the results are partial.
11. As a new user, I want results to stay put while the build commits in the background and re-run only when I type or when the build ends, so that the list never jumps under me.
12. As a new user, I want build progress as one quiet line at the foot of the left pane, so that it doesn't pull my attention.
13. As a new user, I want the progress line to go away and the placeholder to say "Search 20,000 notes" when the build ends, so that I know search covers everything.
14. As a user who quits mid-build, I want the next launch to index only what's missing, so that no work is repeated.
15. As a user with unreadable, oversized or badly encoded files, I want the build to skip or cope with them quietly and list them in Settings with reasons, so that one bad file doesn't stop indexing.
16. As a user who installed from the tarball, I want one offer to add Sought to my app launcher, which I can dismiss for good, so that I can open it like any other app.
17. As a privacy-minded user, I want the update check offered once, off by default, and nothing on first run to touch the network, so that Sought stays offline unless I say otherwise.

### Searching

18. As a searcher, I want results to update within one frame of each keystroke, so that search feels instant.
19. As a searcher, I want to start typing anywhere in the window and have it go to the search box, so that I never have to click it first.
20. As a searcher, I want `/` to focus the search box, so that I can get back to it from anywhere.
21. As a searcher, I want to find notes whose words I don't remember, by meaning, so that a paraphrase still finds the note.
22. As a searcher, I want exact keyword searches to put the note with those words at or near the top, so that meaning search never buries what I typed.
23. As a searcher, I want one row per note, scored by its best passage, with "+N more in this note" to expand the rest, so that a long note doesn't fill the list.
24. As a searcher, I want each row to show the note title, the passage's heading path and a two-line excerpt, so that I can judge it without opening it.
25. As a searcher, I want matched words highlighted, with exact matches, word forms and close spellings styled differently, so that I can see why a result matched.
26. As a searcher, I want the sentences closest in meaning to my query marked in their own style, so that I can see meaning matches as well as word matches.
27. As a searcher, I want a small two-part meter on each row showing how much of its score came from words and how much from meaning, so that I can tell which side found it.
28. As a searcher, I want my last word to match as a prefix while I'm still typing it, so that results make sense mid-word.
29. As a searcher, I want words of five letters or more to tolerate one typo, so that a misspelling still finds the note.
30. As a searcher, I want stemming that also keeps exact forms, so that "indexing" finds "index" but an exact match still ranks first.
31. As a searcher, I want code identifiers split into their parts, so that `bufferPool` and `buffer_pool` are found by "buffer pool".
32. As a searcher, I want accents and case ignored, so that "cafe" finds "Café".
33. As a searcher, I want a note's title, aliases and folder path to count more than its body, so that the note named for my query wins.
34. As a searcher, I want meaning search to wait until I finish a word (a space, or about 300 ms of stillness), so that half-typed words don't add noise.
35. As a searcher, I want an answer card quoting the 1 to 3 sentences that best answer my query, from at most two notes, each linking to its note and heading, so that I sometimes don't need to open anything.
36. As a searcher, I want the answer card shown only when the evidence is strong, so that it's rarely wrong.
37. As a searcher, I want the answer card to stay in place, dimmed, while I keep typing, and never push the list down, so that the list never moves under my eyes.
38. As a searcher, I want `#tag` in a query to filter to notes with that tag in frontmatter or the body, with nested tags matching their parent, so that I can narrow by tag.
39. As a searcher, I want `#tag` alone to list tagged notes, newest first, so that a tag works as a browse.
40. As a searcher, I want ↑/↓ to move the selection and the reader to follow at once, so that I can compare results without opening each.
41. As a searcher, I want Enter to move focus into the reader and Esc to go back one step, so that I can read and return by keyboard alone.
42. As a searcher, I want a clear message when nothing matches, so that I know it's not still loading.
43. As a searcher with several vaults, I want a vault switcher at the foot of the left pane that restores each vault's own state, so that switching doesn't lose my place.

### Reading

44. As a reader, I want the opened passage shown on a raised surface in the full note, so that I see the match in its context.
45. As a reader, I want Markdown rendered cleanly in Inter with code in my system monospace font, so that notes are pleasant to read.
46. As a reader, I want the note title from frontmatter `title`, else the filename, and a leading H1 equal to it not shown twice, so that the header is clean.
47. As a reader, I want aliases as one muted line under the title, only when present, so that I learn other names without clutter.
48. As a reader, I want a collapsed Properties row that expands to the frontmatter keys and values, remembered open or closed across notes, so that metadata is there when I want it.
49. As a reader with malformed frontmatter, I want it shown as a raw code block, so that nothing is silently lost.
50. As a reader, I want wiki links and relative Markdown links to open their target in the reader, resolved the way Obsidian does (exact path, then filename, nearest folder wins), so that links go where I expect.
51. As a reader, I want `#heading` and `#^block-id` links to land on that passage, so that deep links work.
52. As a reader, I want Ctrl+click on a link to open the target in Obsidian or my default app, so that I can jump to editing.
53. As a reader, I want unresolved links muted with a dotted underline and a tooltip saying no such note exists, so that broken links are obvious but quiet.
54. As a reader, I want `https://` links to open in my browser, with Sought itself making no request, so that the app stays offline.
55. As a reader, I want note embeds shown one level deep as quoted blocks with a clickable source line, so that embedded content reads naturally.
56. As a reader, I want images, including embedded ones, rendered inline and capped at the text width, so that diagrams are visible.
57. As a reader, I want PDF, audio and video embeds shown as one row that opens in my default app, so that they aren't silently dropped.
58. As a reader, I want callouts as quiet blocks, foldable callouts starting collapsed, `==highlights==` in neutral grey, comments hidden, block IDs hidden and Dataview blocks labelled "Dataview query (runs in Obsidian)", so that Obsidian syntax doesn't show as noise.
59. As a reader, I want clicking a body `#tag` to run a tag search, so that tags are navigable.
60. As a reader, I want a back/forward reading trail (`Alt+←/→` and buttons in the reader bar) when I follow related passages, links or citations, so that I can retrace my path.
61. As a reader, I want picking a new search result to start a new trail, and opening notes from the tree to add to the current one, so that the trail matches how I'm moving.
62. As a reader, I want the note I'm reading reloaded in place, at the same scroll position, when it changes on disk, so that I always see the current text.
63. As a reader, I want a deleted open note to stay on screen with "This note was deleted", and the trail to skip it, so that I'm not dropped somewhere confusing.
64. As a reader, I want a renamed open note followed to its new path, so that renames don't break my place.
65. As a reader, I want to open the current note in Obsidian or my default app, so that I can edit it.

### Related passages in the margin

66. As a reader, I want the margin to show up to five passages from other notes that are close to the passage I'm reading, so that I find connections I forgot.
67. As a reader, I want "the passage I'm reading" to be the one at the reading line, about a third of the way down, and clicking a passage to make it current, so that the margin follows my eyes.
68. As a reader, I want related passages found by meaning or by rare shared words, each with its own closeness cut-off, so that weak matches don't appear.
69. As a reader, I want passages from the current note hidden, and notes already in my trail shown muted, so that the margin shows something new.
70. As a reader, I want each related row to show the note title, heading path and the sentence closest to what I'm reading, so that I can judge it at a glance.
71. As a reader, I want the margin to wait until scrolling has been still for about 150 ms, keep the old list until the new one is ready and swap with no animation, so that it never flickers while I scroll.
72. As a reader, I want "Nothing else in this vault is close to this passage." when there's nothing, so that an empty margin isn't a mystery.
73. As a reader, I want the note outline below the related list, marking the current section, so that I can see where I am in a long note.
74. As a keyboard user, I want `Alt+R` to focus the related list, with arrows, Enter and Esc, so that I can follow connections without the mouse.
75. As a reader, I want `Ctrl+\` and a Settings switch to hide the margin, remembered across launches, so that I can read without it.
76. As a reader in a narrow window (below 1180 px), I want a "Related" button that opens the margin as a side sheet, so that the text keeps its width.

### Browsing files

77. As a browser, I want a `Files | Search` toggle at the top of the left pane, with `Ctrl+E` to switch, so that reading without searching is one key away.
78. As a browser, I want the tree to show the active vault's folders and notes, folders first, in natural case-insensitive order, without `.md`, hiding excluded and Markdown-less folders, so that it's clean.
79. As a browser, I want ↑/↓ in the tree to move the reader along, with one run of presses counting as one trail entry, so that skimming doesn't flood the trail.
80. As a browser, I want → to expand, ← to collapse or go to the parent, Enter to focus the reader and Ctrl+Enter to open the note outside, so that the tree is fully keyboard driven.
81. As a browser, I want typing a printable key in the tree to switch to Search and start searching, so that I never have to switch modes by hand.
82. As a browser, I want switching to Files to reveal and highlight the open note once, so that I see where I am.
83. As a browser, I want a context menu with Open in Obsidian or the default app, Copy path and Show in file manager, plus a Collapse all button, so that common actions are close.
84. As a browser, I want the tree to update live from file changes without moving my selection, so that it stays accurate.
85. As a browser, I want the tree available before the first index build finishes, so that I can read straight away.
86. As a user, I want `Ctrl+P` to open a fuzzy note finder over path, title and aliases that shows recent notes when empty and answers within one frame at 100k notes, so that I can jump to a note I know.
87. As a user, I want the finder to offer a full search on Enter when nothing matches, so that a miss isn't a dead end.

### Launching

88. As a returning user, I want the window to appear in under 200 ms at 20k notes, so that Sought opens like a native app.
89. As a returning user, I want the first frame to be complete (the tree at my note, an empty focused search box and my last note at its scroll position), with no splash, skeleton or fallback font, so that nothing pops in.
90. As a returning user, I want my last mode, expanded folders and last note restored per vault, so that I pick up where I left off.
91. As a returning user on a dark desktop, I want the first frame drawn dark, so that the window never flashes light.
92. As a returning user, I want notes changed while Sought was closed picked up quietly after launch, so that the index is current without a wait.
93. As a returning user whose last note was moved or deleted, I want the first frame to say so ("This note was moved or deleted. Pick another from the tree."), so that I'm not shown stale text.
94. As a user with a huge vault, I want Sought usable at 100k notes, so that it scales with my notes.

### Settings

95. As a user, I want Settings to open in place of the reader from a button or `Ctrl+,`, with Esc to go back, as one scrolling page, so that it's quick to reach.
96. As a user, I want every setting to apply and save instantly with no Save button, so that nothing is lost.
97. As a power user, I want settings in one human-readable TOML file that I can edit by hand while Sought runs, so that I can script or sync my config.
98. As a user with a broken config file, I want Sought to fall back to defaults and say so in one sentence, so that it still opens.
99. As a user, I want to add, remove, rename and reconnect vaults, with removal deleting only the index and never touching the vault, so that managing vaults is safe.
100. As a user, I want each vault to show its note count, index status, skipped notes and a watch-limit notice when relevant, so that I can tell its state.
101. As a user, I want hidden folders and Obsidian's own excluded files left out by default, and my own folders or globs per vault, so that junk stays out of results.
102. As a user, I want to choose per vault whether notes open in Obsidian or the default `.md` app, with Obsidian as the default when the vault has a `.obsidian` folder, and a fallback with one sentence when Obsidian can't handle it, so that "Open" always works.
103. As a user, I want theme (follow system, light, dark), app zoom (`Ctrl+=`, `Ctrl+-`, `Ctrl+0`, remembered) and motion (follow system, reduce, full), so that the app suits my eyes and desktop.
104. As a user, I want a read-only "Meaning search" line naming the model, saying it runs locally and giving its size, so that I know what's running.
105. As a user, I want to rebuild a vault's index, install or remove the launcher entry, switch the update check and see About (version, licences, index location), so that maintenance is in one place.
106. As a user who installed from a package manager, I want self-update and launcher install hidden with "Updates come from your package manager.", so that Sought doesn't fight my package manager.
107. As a user, I want `Ctrl+/` to list every shortcut and tooltips to show them, so that I can learn the keys.

### Install and update

108. As a tarball user, I want `sought --install` to copy the binary to `~/.local/bin` and write the launcher entry and icons, so that Sought appears in my launcher.
109. As a tarball user, I want `sought --uninstall` to undo that while keeping my config and indexes, and `--purge` to remove them too, so that removal is clean and my choice.
110. As a new user, I want an `install.sh` one-liner that checks the download's SHA-256 before installing, so that a corrupt or swapped file is refused.
111. As an Arch user, I want a `sought-bin` AUR package, so that Sought installs and updates like my other software.
112. As a user who opted in, I want at most one update check a day after the window shows, and a new version offered as one sentence that downloads, verifies and replaces the binary and asks for a restart, so that updating is easy and safe.
113. As a user on an older distro, I want the binary to run on glibc 2.35 or newer, so that Ubuntu 22.04 works.

### Accessibility

114. As a screen-reader user, I want every list row and custom control to expose a role and a label, so that Orca can read the app.
115. As a keyboard-only user, I want every action reachable by keyboard, so that I never need the mouse.
116. As a motion-sensitive user, I want no animation on keyboard or frequent actions, and motion that follows my reduce-motion choice, so that the UI stays calm.
117. As a user with a narrow window (below 900 px), I want search and reading as two screens with Esc to go back, so that the app works when tiled.

### Trust

118. As a user, I want Sought never to write to my vault, so that my notes are safe.
119. As a user, I want the index stored outside my vault in my data folder, so that my vault and its sync stay clean.
120. As a user, I want a crash at any moment to leave the index searchable at its last committed state, so that I never lose an index or have to rebuild.
121. As a maintainer, I want ranking changes judged against the pinned evaluation vaults, with held-out targets as a gate, so that search quality can't quietly regress.

## Implementation Decisions

### Shape

- One Rust workspace with three parts: an **engine** library (no UI, no D-Bus, no GPUI), the **app** binary (GPUI views over a headless app state, plus desktop integration and the CLI) and an **xtask** for the evaluation gate and release chores. Tooling scripts are Rust xtasks, not shell (design standards).
- The engine is the deep module. Its interface is small and stays small: open a vault, sync it, and the read operations below. Segment files, the manifest, term analysis, the vector format and the fusion maths are hidden inside it.
- All code follows [docs/design-standards.md](../../docs/design-standards.md). See "Engineering constraints" below for how it applies here.
- Licence is MIT or Apache-2.0 (dual-licensing is the Rust norm); pick one at the first commit.

### Engineering constraints (docs/design-standards.md)

The design standards are settled before any code is written, not discovered during review. Every ticket is checked against them twice: **before coding**, when the ticket's types, interfaces, limits and allocation plan are designed against the standards; and **after coding**, when the diff is reviewed against the standards' review checklist, red flags and hard rules. A ticket isn't done until that review passes.

1. **Hard rules, without exception.**
   - No recursion. Markdown nesting and tree walks use explicit bounded stacks.
   - Every loop and queue has a fixed upper bound.
   - Average at least two `assert!` per function, never `debug_assert!`. Release builds use `panic = "abort"` and `overflow-checks = true`.
   - No function over 70 lines and no line over 100 columns.
   - No `as` numeric casts, no `unwrap()` and no `_ =>` wildcard on enums we own.
   - `#![forbid(unsafe_code)]` everywhere except one memory-mapping module, where every block has a `// SAFETY:` comment.
   - Every type, field and function has a doc comment, and every error is handled.
   - `clippy::pedantic` plus `unwrap_used`, `as_conversions`, `arithmetic_side_effects`, `undocumented_unsafe_blocks` and `large_types_passed_by_value`, denied in CI.
   - The toolchain is pinned with `rust-toolchain.toml`.
2. **No allocation after startup on hot paths.** The keystroke search path, the related lookup, the note finder and sentence scoring run on buffers sized at startup and reused in place. That covers the top-100 candidate lists per side, the fusion scratch, the row, mark and excerpt output, the query term buffer and the per-sentence scores. Tests run these paths under a global allocator that panics after startup.
3. **A limit on everything.** Each limit is a named constant with a compile-time assertion of how it relates to the others. Before measurement each one is a placeholder; the value is set when its ticket measures it. Limits to set:
   - notes per vault: a hard ceiling above the 100k warning, which sizes the startup allocations
   - passages per note, and words per passage (about 200)
   - query length, in bytes and in terms
   - live segments before a merge is forced
   - watcher events per commit batch
   - pending related lookups (one: a new lookup cancels the old)
   - Markdown nesting depth, and embed depth (one)
   - results per side (100), rows shown, and related passages (5)
   - file size to index (about 5 MB)
   - `obsidian.json` entries read
4. **Design it twice.** Before code, the engine interface and the headless app state each get at least two very different sketches, compared mainly on how easy they are for the calling code. For the engine: a handle with query operations, or a single command-in, event-out loop on its own thread. For the app state: a reducer over events, or state objects with methods. The comparison and the choice are written down.
5. **Errors.** Each module has its own error enum. Errors are defined out of existence where possible:
   - an unresolved link is a result, not an error
   - a skipped note is a record, not an error
   - removing a vault that's already gone succeeds
   
   What's left is decided in the engine design ticket. A corrupt manifest or segment is handled like a crash: fall back to the last valid manifest, else rebuild. A full disk stops the commit and keeps the old manifest. A vault folder that goes missing marks the vault disconnected. Programmer errors are assertions and crash.
6. **A synchronous core.** The engine is plain synchronous Rust on threads it owns, with no `async`. Async code (GPUI executors, D-Bus portal calls, the update check) stays at the app's edges. The engine runs at its own pace and batches external events (watcher events every 300 ms, config reloads), rather than reacting to each one.
7. **Sized types and indexes.** Everything stored uses explicitly sized types (`u32` note, passage and segment IDs, `u64` offsets and hashes). Relationships are indexes into startup-allocated tables, not references, `Rc` or `Arc<Mutex<_>>`. Segment and manifest data get paired assertions: once before writing and once after reading.
8. **Minimal dependencies, each justified.** Each crate is justified in its ticket along with what it pulls in. `Cargo.lock` is committed, and `cargo deny` and `cargo tree` run in CI. Already chosen: GPUI, gpui-component, fst, roaring, pulldown-cmark. To justify or replace:
   - a TOML parser
   - D-Bus for the portals (or a minimal hand-written call)
   - Snowball stemming
   - Unicode segmentation and normalisation
   - a content hash
   - an HTTP client for the opt-in update (or `curl` as a child process)
   - `notify`, compared with raw inotify, since Sought is Linux-only
9. **Measure early.** A micro-benchmark harness (an xtask) exists from the first engine ticket. It times the keystroke path, the related lookup, the finder and commits at 20k and 100k notes, and it keeps a baseline. Any change that doesn't measurably help is backed out unless it also simplifies the code.

### Engine interface (operations, not signatures)

- **Open a vault** from its folder and its index folder. Returns a handle that reads the manifest and memory-maps committed segments. Opening never writes the vault and never blocks on the meaning model.
- **Attach the meaning model** once blink-8M has loaded on its thread. Before that, search runs word-only.
- **Sync**: a launch rescan (path, mtime and size; hash differing notes; same hash at a new path is a rename that reuses passages), and an apply-changes call fed by the file watcher. Commits are batched about every 300 ms. Both report progress as committed and total note counts.
- **Search** takes the query text and a flag for whether the last word is complete. It returns note rows (best passage, other passages, heading paths, excerpt spans), match marks by kind (exact, word form, close spelling, meaning sentence), the word/meaning share per row, an optional answer card, and how many notes were searched against the total.
- **Related** takes a passage ID and returns at most 5 qualifying passages from other notes, each with its closest sentence. Results are cached per passage and the cache is dropped when the manifest changes.
- **Resolve link** takes a linking note and link text and returns a note, a passage or unresolved.
- **Tree** returns the folder and note structure after exclusions, built from a directory scan, so it exists before the first build ends.
- **Find note** is the fuzzy finder over path (filename weighted), title and aliases.
- **Parse note for reading** returns the rendered model of one note read from disk (blocks, embeds one level deep, link targets, Properties, outline). The reader never reads note text from the index.
- **Skipped notes** lists files that were not indexed and why.

### Passages and parsing

- Markdown is parsed with pulldown-cmark (wikilink support) unless building shows comrak 1.0 is needed. Parsing is bounded and never recursive.
- One passage per heading section. Long sections split at paragraph breaks with a cap of about 200 words (tune at build time). Short sections merge into the next under the same parent. Every passage carries the note title and heading path.
- Frontmatter: keys named title, alias or aliases (any case) feed the title field; tags feed the heading field and the tag filter; every other key is stored filter-only and shown under Properties. Frontmatter is not embedded.
- Links are indexed as displayed text (label, else the target name without path or `#` part). Raw link syntax never enters the word index or the embedded text. `%%comments%%` and Dataview blocks are not indexed. Code blocks are indexed for words only. Embedded note text belongs to its own note, never the host.
- Body `#tag` needs a non-digit character; `#` inside a word or starting a heading is not a tag. Nested tags also index their parents.
- Unreadable files are skipped, invalid UTF-8 is decoded lossily, and files over about 5 MB (tune) appear in the tree and open in the reader but aren't indexed. Each skip is recorded with its reason.

### Terms (word index)

- Lowercase, Unicode-normalise, fold diacritics; split on Unicode word boundaries and split code identifiers into parts.
- English Snowball stemming with exact forms kept as well. The last typed word matches as a prefix. Words of 5 or more letters tolerate one edit. No stop-word list.

### Index storage (ADRs 0002, 0003)

- Our own word index: `fst` term dictionary and `roaring` postings. tantivy is the fallback only if ours misses the eval gate or the performance targets.
- Each batch of changed notes becomes one immutable segment holding postings and int8 vectors together. A manifest lists live segments and deleted passages. A commit writes and flushes the segment files, then atomically renames a new manifest. Stray files are removed on open, and a background thread merges small segments. There is no write-ahead log.
- The manifest also holds the path table (for link resolution and rename detection) and per-note hashes.
- One index per vault in `$XDG_DATA_HOME/sought/vaults/<vault-id>/`. The vault ID is the path plus a random suffix kept in config, so a moved vault can be reconnected.

### Meaning search

- blink-8M static is the only embedding preset in v1, compiled into the binary, with no C or C++ on the path (ADR 0001). ONNX Runtime is not shipped in v1.
- Passages are embedded as "title > heading path", a blank line, then the passage text. The prefix is required (dropping it lost 0.055 nDCG@10).
- Vectors: flat scan over memory-mapped int8 vectors, then full-precision re-scoring of the top 100. A binary first pass turns on above about 200k passages. No ANN index.

### Ranking

- The word side is BM25F over passages, with title x3, folder path x2 (heading path inside the path field), aliases x3 and body x1. The weights are fixed, not settings. The meaning side is blink-8M. Each side returns its top 100 passages.
- Fusion: reciprocal rank fusion, score 1/(10 + rank) per side, summed. No score normalisation and nothing to tune.
- Rows are grouped per note by best passage. Same-titled notes are not folded.
- Meaning search embeds only completed words. A one-word query is word-only until the word completes.
- `#tag` terms filter on the tag field; the other words rank inside the filter; tags alone sort newest first.
- The meter shows each side's share of the fused score.
- Meaning-sentence marks: score each sentence of the shown passage against the query with the static model and mark the closest.
- Answer card: the 1 to 3 most similar sentences from the top 3 passages and at most 2 notes. It shows only when the top result has a word match and its best sentence clears a similarity threshold. The threshold is set by measurement: the card must appear for at least half the queries with a `heading` label and be right when it does. Label more `heading` queries before tuning; only 7 exist today.

### Related passages

- Two candidate sides: blink-8M nearest neighbours of the passage vector, and BM25 using the passage's 12 highest-IDF terms as the query. A candidate qualifies when its meaning similarity clears one cut-off or its word score clears another. Both cut-offs are applied before fusion and set by measurement on the evaluation vaults. Qualifiers are ordered by RRF (k=10), and at most 5 are kept.
- Passages from the current note are excluded. Passages with no vector (code only) use the word side only.
- Lookups run off the UI thread and cancel when superseded. Worst case at 100k notes is about 7 ms for the int8 scan (2 ms with the binary pass) plus the BM25 query.

### Links

- Resolve `[[target]]` by exact vault-relative path, then filename case-insensitively. Among several matches, the one nearest the linking note's folder wins, then the shortest path. `#heading` resolves by heading path and `#^id` to the passage holding that block. A missing heading or block opens the note at the top.
- Relative Markdown links are URL-decoded, resolved against the linking note's folder, and behave like wiki links. `[[alias]]` stays unresolved. Links outside the vault or to non-Markdown files open in the default app. No link graph is stored.

### Headless app state

- All behaviour that isn't drawing lives in one app state that takes events (keys, search results, related results, file changes, build progress, model ready, theme change, window width) and produces the view model. GPUI views only render it and turn input into events.
- It owns: focus and type-anywhere routing; left-pane mode (Files or Search) and its per-vault memory; selection and the reader following it; the reading trail (new trail from a search result, tree opens append, one arrow run counts as one entry, deleted notes skipped); the completed-word rule and the 300 ms pause; the rule that results re-run only on a keystroke or at build end, keeping the selected row; answer-card dimming while typing; the current passage at the reading line, the 150 ms stillness before a related lookup, and keeping the old list until the new one arrives; width breakpoints (1180 px side sheet, 900 px two screens); the Settings, shortcuts and note-finder panels; the one-at-a-time first-run offers.
- Per-vault UI state (last note and scroll, mode, expanded folders) and app zoom persist in the data folder, not the TOML config.

### Startup (ticket 17)

- Before the window opens, `main` does the following in order: start the blink-8M load thread, read the colour scheme from the settings portal synchronously (light if there's no portal), read the manifest and the tree, read and parse the last note from disk, map the word index, then start GPUI with Inter from embedded bytes and the theme tokens. The first frame is complete and nothing draws progressively.
- After the first frame: join the model and map vectors, then run the launch rescan off the UI thread, then start inotify. A missing last note is reported in the first frame because its read failed in `main`.
- GPUI appearance events are only a hint. On one, re-read the portal off the UI thread and apply its answer.
- Cut the GPU adapter probe, which measured 143 ms to mapped. Either patch the pinned GPUI to try the compositor's GPU first, or remember the last working Vulkan driver and select it with `VK_LOADER_DRIVERS_SELECT`, retrying without the filter on failure. Pick the one that's smaller to maintain.
- Target on the reference machine: window mapped within 200 ms warm at 20k notes and within 250 ms cold at 100k. The first launch after a GPU driver update is exempt.
- The keystroke path at 100k measured 10 to 11 ms (word lookup, int8 scan, RRF). That is tight for one frame, so the build must re-measure it and use the binary first pass earlier if needed.

### File watching

- inotify through the `notify` crate, committing about every 300 ms. If the watch limit runs out, rescan on window focus and show the notice in the vault's Settings.
- An open note changed on disk reloads in place and keeps the scroll position. Renames are followed. A deleted open note stays with its notice.

### UI toolkit (ADR 0004)

- GPUI pinned exactly to `gpui-pre` 0.3.14, with `gpui-base` and `gpui-component` 0.11 for the text input and the virtualized lists. Upgrades are deliberate tasks.
- Every list row and custom control sets an accessibility role and label.
- Layout and look follow `docs/ui-design.md`: a 320 px left pane at 13 px text with a 52 px top row; Radix-style 12-step grays; one accent, which is the word-match colour; Inter 400 and 500; hairline rings; no animation on frequent actions. Marks: blue for word matches (exact with a wash, word forms plain, close spellings dotted) and amber for the closest meaning sentence.

### Config and desktop integration

- Config is `$XDG_CONFIG_HOME/sought/config.toml`, watched for hand edits. An unreadable file falls back to defaults with a notice.
- Default exclusions: hidden folders plus Obsidian's "Excluded files" from `.obsidian/app.json`. Per-vault folders or globs are added on top. `.gitignore` is not read.
- Vault detection reads `obsidian.json` from the native, Flatpak and Snap locations and drops paths that no longer exist.
- Folders are picked through the XDG FileChooser portal, with the typed-path fallback when the portal has no backend.
- Open externally uses `obsidian://open?path=<absolute path>` when the vault's setting is Obsidian, a handler is registered (`xdg-mime query default x-scheme-handler/obsidian`) and the vault is listed in `obsidian.json`. Otherwise it uses `xdg-open`. Web links go through `xdg-open`.

### Release (ticket 11)

- App ID `io.github.ppramanik62.Sought`; command `sought`; data in `$XDG_DATA_HOME/sought/`.
- One dynamically linked x86_64 glibc binary, built in an `ubuntu:22.04` container, with a CI `readelf -V` check that the glibc floor is 2.35.
- Tarball `sought-<version>-x86_64-linux.tar.gz` with the binary, `LICENSE` and the third-party licences. The `.desktop` template and icons are compiled into the binary.
- `--install`, `--uninstall` and `--purge` work as the user stories describe. `install.sh` checks the SHA-256 and then runs `--install`. The AUR `sought-bin` package repackages the tarball.
- Self-update: an opt-in daily GET of a `latest.json` release asset after the window shows, then download, SHA-256 check, replace the `~/.local/bin` copy and ask for a restart. It's hidden when the binary's path isn't writable by the user.

## Testing Decisions

### What makes a good test

- Test through a seam, by external behaviour only: what a user or caller can observe (results, their order, marks, the view model, files on disk). Never assert on segment layout, private types or call order.
- Per the design standards: test valid data, invalid data and data as it goes from valid to invalid; test the error paths; fix bugs test-first; describe each test's goal and method at its top. Assertions in the code are the first line of defence and the tests exercise them.
- Fixture vaults are small folders of real Markdown written for the test, built into real indexes in a temporary directory. No mocks of the engine's own parts.
- Hot paths are tested under a global allocator that panics on any allocation after startup.
- Each limit from "Engineering constraints" gets a test at the limit and one past it.

### Seams (confirmed with the user)

1. **Engine (main seam).** Every engine behaviour is tested by opening a fixture vault and calling the engine's public operations:
   - Parsing: passage splitting and merging, heading paths, frontmatter keys in any case, link display text, tags (including nested tags and non-tags), comments, Dataview blocks, embeds not indexed into the host, oversized, unreadable and invalid-UTF-8 files.
   - Terms: stemming with exact forms, prefix on the last word, one-edit tolerance from 5 letters, identifier splitting, diacritics.
   - Ranking behaviour on hand-made cases: field weights, note grouping, `#tag` filters, the completed-word rule, the presence and absence of the answer card.
   - Related: exclusion of the current note, the cut-offs, at most 5, word-only for passages with no vector.
   - Link resolution: path, filename, nearest folder, shortest path, `#heading`, `#^id`, relative Markdown links, aliases left unresolved.
   - Sync: add, edit, delete, rename by hash, quit mid-build and resume, the watch-limit fallback.
   - Crash safety: kill between segment flush and manifest rename and check the previous manifest is still searchable; stray files removed on open.
   - Tree and note finder: order, exclusions, fuzzy ranking.
   - Read-only: every test checks that the fixture vault's bytes and mtimes are unchanged afterwards.
   - Deterministic simulation: a seeded random sequence of vault edits, syncs and simulated crashes, after which search results must equal a fresh build of the same files.
2. **Evaluation gate.** An xtask runs the engine over the three pinned evaluation vaults and their 105 queries (`eval/`; fetched, never committed). It fails unless held-out scores meet the ticket 08 targets:

   | Measure | Required |
   |---|---|
   | Overall nDCG@10 | above 0.600 (BM25 over whole notes) |
   | Keyword R@10 | 1.00 in de-wiki and blue-book, no worse than BM25 in tldr |
   | Keyword nDCG@10 | within 0.05 of BM25 over whole notes, per vault |
   | No-overlap R@10 | at least 0.10 overall |

   The same xtask measures the answer-card threshold and the related-passage cut-offs, and times the keystroke path at 20k and 100k notes (synthetic vaults made by copying the evaluation vaults, as ticket 17 did).
3. **Headless app state.** Feed event sequences into the app state and check the resulting view model, with no GPUI. This covers type-anywhere routing, the trail rules, the result re-run rule during a build, answer-card dimming, the 150 ms related debounce and keeping the old list, width breakpoints, per-vault state restore, a deleted or renamed open note, and the order of the first-run offers. Time is an input event, so timing rules test deterministically.
4. **Install CLI.** Run the real binary with `--install`, `--uninstall` and `--purge` against a temporary HOME and check the files that appear and disappear. Also check that a non-writable binary path hides self-update.

### Prior art

- There is no Rust test code yet. `eval/check.py` and `eval/rank_exp.py` are the Python prior art for the evaluation gate: the query format, the no-overlap check and the metric definitions. The xtask must reproduce `check.py`'s BM25 floor before it gates anything.
- The deleted ticket 17 prototype's timing method (ms from exec to each mark, medians of 3 to 5 launches) is the method for launch measurement. The UI-toolkit prototype's AT-SPI dump (`prototypes/ui-toolkit/a11y_dump.py`) is the method for the manual accessibility check.

### Manual checks at release

- Launch time on the reference machine against the 200 and 250 ms targets.
- Orca speech over the result list, tree, reader and margin.
- Smoke test on Ubuntu 22.04 and 24.04, current Fedora and Arch: launch, add a vault, search, open a note.

## Out of Scope

- Non-English vaults and multilingual presets; transformer presets and ONNX Runtime; building static and transformer vectors side by side.
- ANN (HNSW-style) vector indexes.
- macOS, Windows, aarch64 and Flathub.
- PDF and plain-text indexing.
- Text generation; the answer card is extractive only.
- The time strip, the desk of pinned passages and the map of meaning.
- Backlinks, a stored link graph and a "Linked" margin group.
- Editing notes or writing anything into a vault: never.
- A global hotkey, a background process or a tray icon.
- Editable keyboard shortcuts, a font picker, a density setting, an accent picker and a custom open command.
- Folding same-titled notes in results, and reserving result slots for meaning-only hits (revisit after v1 if testing shows they get lost).

## Further Notes

- **Values set at build time by measurement:** the passage word cap (about 200), the file size cap (about 5 MB), the answer-card threshold, the two related-passage cut-offs, the binary-first-pass threshold (about 200k passages), and the choice between the two GPU probe fixes.
- **Known risks:**
  - Keystroke time at 100k notes is 10 to 11 ms.
  - Cold launches at 100k measured 214 to 241 ms against the 250 ms target, without the probe fix.
  - Real Orca speech has not been tested.
  - GPUI is pre-1.0. GTK4 is the documented fallback if GPUI fails the launch or accessibility checks (ADR 0004).
  - tantivy is the fallback if our word index misses the gate (ADR 0002).
- **Known ranking gaps:**
  - tldr paraphrase R@1 is 0.50.
  - Near-duplicate platform notes crowd results.
  - Short metaphorical no-overlap queries are missed by both models.
  - Fusion lowers no-overlap recall (0.13) below meaning search alone (0.26). The answer card and meaning marks are where meaning-only hits are meant to show.
- **Obsidian behaviour** in link resolution and embeds follows Obsidian's documented rules and was not checked against a live install. Check it during the build.
- **Flathub** needs a check that inotify events pass through the document portal's FUSE mount before any Flathub work.
- The tldr pages are CC-BY-4.0. Credit tldr-pages if any of their text is ever redistributed, for example in test fixtures. Prefer hand-written fixtures.
- Next step: `/to-tickets` to split this spec into implementation tickets under `.scratch/v1-spec/issues/`, numbered after the existing 18. The first tickets are design only: the workspace setup with lints, toolchain and release profile, then the "design it twice" sketches for the engine interface and the headless app state, with the error enums and limits. No feature code is written before those are settled. Every ticket ends with a review against `docs/design-standards.md`.
