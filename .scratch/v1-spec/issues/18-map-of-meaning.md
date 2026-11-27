# Map of meaning

Type: prototype
Status: open
Blocked by: 01, 07, 08

## Question

Notes placed by meaning, lighting up as you type. It's in scope for v1, but nothing about it is decided. Is it worth its cost, and if so, what is it?

To decide:

1. **Purpose.** What does someone do with it that search and the tree don't already give them? If there's no clear answer, move it to out of scope.
2. **Where it lives.** A third mode of the left pane next to Files and Search, the reader pane (like Settings), or its own window?
3. **Layout.** How 2D positions are computed from blink-8M vectors (UMAP, t-SNE, PCA, or something simpler), when they're computed (index build or on open), and whether positions stay stable as notes are added.
4. **Drawing.** How it's drawn in GPUI at 20k and 100k notes (map drawing is an open question in 02), and how it lights up per keystroke within one frame.
5. **Look.** Monochrome and borderless per `docs/ui-design.md`: matches as brightness or size, not colour.
