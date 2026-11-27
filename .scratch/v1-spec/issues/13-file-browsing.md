# File browsing

Type: grilling
Status: resolved
Blocked by: 01, 09

## Question

The user wants to open and read any file in a vault, not only search results, so the app has two use cases: search (primary) and reading any file. How does a file tree fit the split view, what does the reader show for files that aren't Markdown, and how do keyboard and launch behave?

Drafted in the Settings session, not yet answered (recommendation after each):

1. **What "any file" means.** Markdown rendered, plus images, and plain text or code shown as text in the system monospace font; everything else (PDF, `.canvas`, office files) appears in the tree and opens in its default app. Search stays Markdown only. PDFs in the reader go with PDF indexing after v1.
2. **Where the tree lives.** The left pane gets two modes, Search and Files, with a key to switch; the tree replaces the result list and the reader stays. Plus `Ctrl+P` to go to a file by name. Rejected: a third pane (crowds the reader margin), a palette only (no browsing).
3. **Reading a browsed file.** Same reader and margin for Markdown; no margin for text, code and images. Opening from the tree starts a new reading trail, like picking a result.
4. **Launch.** Reopen the last note at its scroll position and the left pane in its last mode; the search box is empty and focused, so typing searches.

Next round, after 1 and 2: type-anywhere and arrow keys inside the tree, what the tree hides (same exclusions as the index?), sort order, and how the tree marks the note in the reader.

This reopens one reason ticket 01 gave for rejecting the "Desk" direction (most launches would land on an empty reader).

## Comments

- 2026-11-27: Q1 answered by the user: "any file" means Markdown files only. No PDFs, images, text, code or other types in the tree or the reader.
- 2026-11-27: Round 1 settled (recommendations taken):
  - Placement: the left pane has two modes, Search and Files; the tree replaces the result list and the reader stays. `Ctrl+P` goes to a note by name. Below 900 px Files takes the list's screen.
  - Hiding: the tree uses the index's exclusions (hidden folders, Obsidian's excluded files, per-vault globs) and hides folders with no `.md` file inside, so it shows exactly the notes search can find.
  - Embedded images in a note (`![[x.png]]`, `![](x.png)`) render inline in the reader. Embeds of other notes belong to Obsidian awareness.
  - Trail: opening from the tree adds to the current reading trail, so Back undoes a hop. Picking a search result still starts a new trail.
- 2026-11-27: Round 2, user's answer on mode switching: the toggle reads `Files | Search`, one shortcut flips between modes, and `Ctrl+P` is a fuzzy note finder with the usual features, UI and keyboard shortcuts. Details and the rest of round 2 are pending.
- 2026-11-27: Round 3 settled (recommendations taken):
  - `Ctrl+E` toggles Files/Search and focuses the shown pane. First run opens in Search; after that the last mode is restored. Typing printable keys in Files switches to Search and searches.
  - `Ctrl+P` note finder: a box at top centre over the split view; empty query lists recent notes; fuzzy subsequence over the path (filename weighted highest) plus frontmatter `title` and `aliases` when present, showing the alias that matched; rows are filename + muted folder + marked matched letters; `↑/↓` or `Ctrl+N/Ctrl+P` move, `Enter` opens in the reader and adds to the trail, `Ctrl+Enter` opens in Obsidian or the default app, `Esc` closes and restores focus; no match shows "No notes named …" and `Enter` runs a full search for it; one frame at 100k notes from an in-memory path list; no live preview.
  - `Ctrl+/` shows every shortcut in the reader pane; controls also show theirs in tooltips; no remapping in v1.
  - Tree: the reader follows the arrow-key selection, and one run of arrow presses is one trail entry; `↑/↓` move, `→` expands, `←` collapses or goes to the parent, `Enter` focuses the reader. Rows are filenames without `.md`, folders first, natural case-insensitive order. Switching to Files expands to, scrolls to and highlights the open note once, then stays put.
  - Launch: reopen the last note at its scroll position, the left pane in its last mode with its expanded folders; the search box is empty and focused. A missing last note leaves the reader empty.
- 2026-11-27: Round 4 settled (recommendations taken):
  - The tree and `Ctrl+P` cover the active vault only; switching vaults restores that vault's last note, mode and expanded folders.
  - Live changes come from the index's inotify watch: added or removed notes update the tree without moving the selection; a renamed open note (same content hash, new path) is followed; a deleted open note stays visible with "This note was deleted" and the trail skips it.
  - Row actions: context menu (right-click or `Menu`) with Open in Obsidian or the default app, Copy path, Show in file manager; `Ctrl+Enter` opens externally; a Collapse all button. Nothing writes to the vault.
  - The tree is a virtualized list (one frame at 100k notes) built from a directory scan, so it is usable before the first index build finishes.
- 2026-11-27: Prototype updated to match: [visual-directions/](../prototypes/visual-directions/README.md) has the Files | Search toggle, tree, `Ctrl+P` finder, row menu, `Ctrl+/` shortcut list, embedded image and launch restore.
- 2026-11-27: After review in the browser: the left pane narrows from ticket 01's 380 px to 320 px and drops to 13 px text like the reader margin; its top row is 52 px, level with the reader bar; the tree marks the open note in weight 500. `docs/ui-design.md` updated (Type, Shape and depth).
- 2026-11-27: New direction from the user: no borders anywhere, shadows instead. Prototype and `docs/ui-design.md` (Colour, Shape and depth, Never) updated: raised surfaces with `shadow-1`/`shadow-2`, a soft edge shadow between panes, a bar shadow only while scrolled, a sunken track for the mode toggle.
- 2026-11-27: Monochrome from the user: the blue accent and the amber meaning colour are gone. Word matches are underlined (solid, light or dotted), the meaning sentence is a neutral wash, the meter is two grays, and the focus ring is `gray-12`. An islands layout (reader floating over a darker base) was considered and dropped. `docs/ui-design.md` updated.

## Answer

Markdown notes only; search stays the primary use case and browsing is the second.

- **Left pane modes.** A `Files | Search` toggle at the top of the left pane; `Ctrl+E` switches and focuses the shown pane. The reader and margin are the same in both modes. Below 900 px Files takes the list's screen. First run opens in Search; later launches restore the last mode.
- **Tree contents.** The active vault only, with the index's exclusions; folders without any `.md` are hidden. Rows are filenames without `.md`, folders first, natural case-insensitive order. Virtualized; built from a directory scan, so it works before the first index build finishes.
- **Tree keys.** `↑/↓` move and the reader follows; one run of arrow presses is one trail entry. `→` expands, `←` collapses or goes to the parent, `Enter` focuses the reader, `Ctrl+Enter` opens externally. Printable keys switch to Search and search. Switching to Files reveals and highlights the open note once.
- **Row actions.** Context menu: Open in Obsidian or the default app, Copy path, Show in file manager. A Collapse all button. Nothing writes to the vault.
- **`Ctrl+P` note finder.** A box at top centre; empty shows recent notes; fuzzy over path (filename weighted), `title` and `aliases`; rows show filename, muted folder, marked letters; `↑/↓`/`Ctrl+N/P`, `Enter` opens and adds to the trail, `Ctrl+Enter` opens externally, `Esc` restores focus; no match offers a full search on `Enter`; one frame at 100k notes; no preview.
- **Trail.** Tree opens add to the current trail; search results start a new one.
- **Reader.** Embedded images render inline. Note embeds belong to Obsidian awareness.
- **Live changes.** Tree updates from the inotify watch without moving the selection; a renamed open note is followed; a deleted one stays with "This note was deleted" and the trail skips it.
- **Launch.** Last note at its scroll position, last mode, expanded folders kept; search box empty and focused. Vault switching restores per-vault state.
- **Shortcuts.** `Ctrl+/` lists them in the reader pane; tooltips show them; no remapping in v1.

This answers ticket 01's objection to the Desk direction: launches land on the last note, not an empty reader.
