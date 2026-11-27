# Map of meaning

Type: prototype
Status: resolved
Blocked by: 01, 07, 08

## Question

Notes placed by meaning, lighting up as you type. It's in scope for v1, but nothing about it is decided. Is it worth its cost, and if so, what is it?

To decide:

1. **Purpose.** What does someone do with it that search and the tree don't already give them? If there's no clear answer, move it to out of scope.
2. **Where it lives.** A third mode of the left pane next to Files and Search, the reader pane (like Settings), or its own window?
3. **Layout.** How 2D positions are computed from blink-8M vectors (UMAP, t-SNE, PCA, or something simpler), when they're computed (index build or on open), and whether positions stay stable as notes are added.
4. **Drawing.** How it's drawn in GPUI at 20k and 100k notes (map drawing is an open question in 02), and how it lights up per keystroke within one frame.
5. **Look.** Monochrome and borderless per `docs/ui-design.md`: matches as brightness or size, not colour.

## Answer

Resolved with the user on 2026-11-27: **out of scope for v1.** No purpose turned up that search, the file tree and the reader margin don't already serve, and the map would cost a minute or more of index build at 20k notes. Questions 2 to 5 don't apply. The prototype was deleted after the decision.

Method: each note's vector is the mean of its passages' blink-8M vectors (title and heading path prefixed, as in 08), laid out in 2D with PCA, UMAP and t-SNE on the three evaluation vaults. Neighbour preservation is the share of a note's 10 nearest notes in 256-d that are still among its 10 nearest on the map.

| | de-wiki (186 notes) | blue-book (1,122) | tldr (7,667) |
|---|---|---|---|
| Neighbours kept: PCA | 0.25 | 0.08 | 0.02 |
| Neighbours kept: UMAP | 0.45 | 0.29 | 0.32 |
| Neighbours kept: t-SNE | 0.47 | 0.32 | 0.42 |
| t-SNE: old notes moved by a rebuild with 10% more notes (share of map width) | 0.21 | 0.15 | 0.10 |
| t-SNE: neighbours kept by notes added without a rebuild | 0.45 | 0.31 | 0.34 |
| Spread of the top 10 results vs 10 random notes (t-SNE) | 0.29 vs 0.39 | 0.21 vs 0.32 | 0.17 vs 0.32 |

What decided it:

1. **Purpose.** The candidate was "notes near my results that search missed". Across 55 relevant notes that the v1 ranking left out of the top 10, the 10 map neighbours of the top 3 results contained 13 (t-SNE) or 12 (UMAP). The real 256-d neighbours, which the reader margin already shows (15), contained 13. The map adds nothing there, and more than half of what it puts next to a note isn't actually near it.
2. **Orientation.** A note's map neighbours share its folder as often as its 256-d neighbours do (blue-book 0.54 vs 0.55), so in a foldered vault the map mostly redraws the tree. In blue-book, `kubernetes` lights up as one blob that is the `devops/kubernetes` folder. In tldr it's 7.7k dots of dust with command-name cluster labels (`pct · vboxmanage`). Matches cluster only loosely (the spread row above).
3. **Stability.** A rebuild moves old notes by 10 to 21% of the map's width, so spatial memory, a map's main promise, doesn't survive one. Adding notes without a rebuild keeps old ones still but places new ones a little worse (tldr 0.34 vs 0.42), and the layout then never reflects the vault as it is now.
4. **Cost.** t-SNE (openTSNE, FFT) takes 41 s at 20k notes and 106 s at 100k on 8 threads, or 53 s and 201 s on one, on top of the index build. There's no mature Rust t-SNE or UMAP; `annembed` builds on `hnsw_rs`, which 03 found thin.
5. **Place.** In the 320 px left pane (variant A), tldr's 7.7k notes and their cluster labels pile into an unreadable heap. It only reads at reader-pane size (variant B), where it would compete with the note itself.

Not measured, because it no longer matters: GPUI drawing at 20k and 100k points (the open question in 02).

Revisit after v1 only with a purpose a test can check, for example a transformer preset whose neighbours survive the projection better, or a use the margin can't serve.

## Log

- 2026-11-27: Layout experiment (`layout_exp.py`, `export.py`) and a two-variant HTML prototype on the eval vaults. The user chose out of scope.
