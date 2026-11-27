# Reader margins

Type: grilling
Status: resolved
Blocked by: 01, 08

## Question

How does the reader margin choose and lay out related passages? Today the prototype shows one hand-picked list per opened passage, plus the note's outline (01).

To decide:

1. **Unit.** Related passages for the whole note, for the opened passage, or for each paragraph as it scrolls past?
2. **Choosing.** Nearest blink-8M vectors (08) alone, or fused with shared words, links and tags? A threshold, so a margin can honestly stay empty ("Nothing else in this vault is close to this passage.")? How many at most?
3. **Excluding.** Hide passages from the same note? From notes already in the reading trail?
4. **Layout.** Aligned beside the paragraph they relate to, or a sticky list? What happens below 1180 px when the margin folds under the text?
5. **Notes opened from the tree.** They have no opened passage (13). What does the margin show at the top of a note?
6. **Cost.** Margins must not slow reading; one flat scan per paragraph at 100k notes may not fit a frame (07).

## Answer

Decided by grilling on 2026-11-27.

1. **Unit.** The **current passage**: the one at the reading line, about a third of the way down the reader. Arriving from search puts the opened passage there; a note opened from the tree starts with its first passage there, so the tree needs no special case. When the view is scrolled to the bottom, the last passage on screen is current. Clicking inside a passage makes it current until the next scroll.
2. **Choosing.** Two candidate sides: blink-8M nearest neighbours of the passage vector, and BM25 with the passage's 12 highest-IDF terms as the query. A candidate qualifies if its meaning similarity clears a cut-off *or* its word score clears one (RRF scores carry no closeness, so the cut-off applies before fusion). RRF (k=10, as in 08) orders the qualifiers; at most 5 are shown. Both cut-offs are set at implementation time by measurement on the evaluation vaults. Passages without a vector (code-only) use the word side only.
3. **Excluding.** Every passage from the current note is hidden; the outline covers the note itself. Notes already in the reading trail stay, muted. Links and backlinks are not a margin signal in v1; [Obsidian awareness](16-obsidian-awareness.md) may revisit.
4. **Layout.** A sticky margin column. "Related" sits on top, headed in muted text by the current passage's heading (the note title before the first heading). Each row shows note title, heading path and the sentence closest to the current passage (per-sentence scoring from 08). Click opens the passage and pushes the trail. `Alt+R` focuses the list; arrows move, Enter opens, Esc returns to the text; listed in `Ctrl+/`. The note outline sits below and scrolls on its own, marking the current section. Empty state: "Nothing else in this vault is close to this passage."
5. **Below 1180 px.** The margin no longer folds under the text. A "Related" button in the reader bar opens the margin (related and outline) as a side sheet over the text; Esc closes it. Same below 900 px. Amends [Visual direction](01-visual-directions.md).
6. **Cost.** A lookup runs when a new passage becomes current and scrolling has been still for about 150 ms; a running lookup is cancelled. It runs off the UI thread (worst case at 100k notes: about 7 ms int8 scan, 2 ms with the binary first pass, plus a 12-term BM25 query). Results are cached in memory per passage and dropped when the manifest changes. The old list stays until the new one is ready, then swaps with no animation. During a first-run build, lookups use committed segments and do not re-run when the build ends.
7. **Hiding.** `Ctrl+\` hides the margin (related and outline), remembered across launches. Settings gets "Show related passages", on by default. Amends [Settings in v1](09-settings.md).

## Amendment (2026-11-27)

[Obsidian awareness](16-obsidian-awareness.md) confirmed links stay out of the margin; backlinks are after v1.
