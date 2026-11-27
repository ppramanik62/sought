# Three visual directions

Type: prototype
Status: resolved

## Question

Which visual direction does the app take? Build three distinct, clickable directions with fake vault data, each covering the search window with passage results and why-it-matched marks, the answer card, and the reader with margin passages. Pick one, or a merge of parts, to carry into the spec.

## Answer

Resolved with the user on 2026-11-26. The app is a **split view**: the result list on the left, the reader on the right, and the reader follows the selection with no navigation. It merges the three prototyped directions; the other two were deleted. Prototype: [prototypes/visual-directions/](../prototypes/visual-directions/README.md). Look and behaviour rules: [docs/ui-design.md](../../../docs/ui-design.md).

1. **Layout.** A 380 px left pane holds the search box, the answer card and the results, with the vault switcher and Settings at its foot. The reader pane holds the note with the opened passage on a raised surface, and a margin with related passages and the note's outline. Below 1180 px the margin folds under the text. Below 900 px the panes become two screens: search, then read, with Esc to go back.
2. **Answer card.** Above the result list. It appears after the 300 ms meaning pause and stays in place, dimmed, while the user types, until the next full result replaces it. Typing never pushes the list.
3. **Keyboard.** Typing anywhere goes to the search box, and `/` focuses it. Up and down move the selection and the reader follows instantly. Enter moves focus to the reader, and Esc goes back one step.
4. **Reading trail.** Following a related passage, a citation or another passage of a note pushes onto a back/forward trail (`Alt+←/→`, and buttons in the reader bar). Picking a new result starts a new trail.
5. **Results.** One row per note: title, heading path, a two-line excerpt and the words/meaning meter, with "N more in this note" expanding the rest inside the row. Marks: blue for word matches (exact with a wash, word forms plain, close spellings dotted) and amber for the sentence closest in meaning.
6. **Look.** Very clean, following Emil Kowalski's design engineering approach: Radix-style 12-step grays, one accent, Inter at 400 and 500, hairline rings, no animation on keyboard or frequent actions. Light and dark follow the system.

Why split over the alternatives. A ("Focus": search, then read, then back) costs a round trip for every comparison, so it became the narrow-window mode. C ("Desk": the reader as home and search as a palette) suits browsing. But the app is read-only and people read in Obsidian, so most launches would land on an empty reader. From C, the split view kept the reading trail and type-anywhere.

Open for later tickets: the map of meaning's place in this layout, first run, and the startup sequence. The prototype's meter shows normalised raw scores, not rank-fusion shares.

## Comments

- 2026-11-26: Prototype built at [prototypes/visual-directions/](../prototypes/visual-directions/README.md): A Column (sequential screens, sidenote margin), B Panes (list, live reader and related together), C Unfold (passage stream, note unfolds in place, context gutter). Waiting on the pick.
- 2026-11-26: Restyled all three to the user's "very clean" direction, written down as `docs/ui-design.md` (tokens, one type family, two weights, bans list, motion numbers). Variants now share one look and differ only in structure.
- 2026-11-26: Rebuilt from scratch after the user asked for a better design based on Emil Kowalski's design engineering approach. `docs/ui-design.md` was rewritten on it, with UX principles first (the list never moves while typing, keyboard first, no animation on frequent actions). The new variants are three mental models: A Focus (search tool), B Split (list beside reader), C Desk (reader home, search palette). Waiting on the pick.
- 2026-11-26: User picked the split view with borrowings from A and C. Built it as the only variant, deleted A and C, and resolved the ticket.

## Amendment (2026-11-26)

The user added a second use case: reading any file in the vault from a file tree. Where the tree sits in this layout, and whether the launch argument against "Desk" still holds, is [File browsing](13-file-browsing.md).

## Amendment (2026-11-27)

Below 1180 px the margin no longer folds under the text: it follows the current passage, so it opens as a side sheet from a "Related" button in the reader bar. See [Reader margins](15-reader-margins.md).
