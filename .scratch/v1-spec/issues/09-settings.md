# Settings in v1

Type: grilling
Status: resolved
Blocked by: 01, 04

## Question

Which settings ship in v1, what are their defaults, and where do they live in the UI? Candidates include vaults and excluded folders, the embedding preset (one global choice; English only in v1), theme and accent, reading font and size, density, motion, what Open does, and passages versus notes as the result style.

## Answer

Resolved by grilling with the user on 2026-11-26. The release-related settings depend on [Release format](11-release-format.md), decided in the same session.

1. **Where.** Settings opens in place of the reader pane, from the button at the foot of the left pane or `Ctrl+,`, and Esc goes back. Below 900 px it is its own screen. One scrolling page of sections, no tabs.
2. **Storage.** One human-readable TOML file at `$XDG_CONFIG_HOME/<app>/config.toml` (it already holds vault IDs, see 07). Every change applies at once and is saved, with no Save button. Hand edits are picked up while the app runs. An unreadable file falls back to defaults, and Settings says so in one sentence.
3. **Vaults.** Add through the XDG folder-picker portal; remove (deletes only the index, never touches the vault); reconnect a moved vault; an optional display name. Each vault shows its note count and index status, including the "watch limit ran out" notice from 07. Excluded by default: hidden folders (`.obsidian`, `.trash`, `.git` and the like) plus Obsidian's own "Excluded files" from `.obsidian/app.json` when present. Each vault can add folders or globs. `.gitignore` is not read.
4. **Embedding preset.** No picker in v1, since blink-8M is the only preset. A read-only "Meaning search" line names the model, says it runs locally and gives its size. No on/off switch. The picker arrives with a second preset.
5. **Theme.** Follow system (default), light, or dark. No accent choice: the accent is the word-match signal colour.
6. **Text.** No font picker and no density setting. App-wide zoom with `Ctrl+=`, `Ctrl+-` and `Ctrl+0`, remembered across launches and shown in Settings. Code blocks and inline code use the system monospace font (fontconfig `monospace`); everything else is Inter.
7. **Motion.** Follow system (default), reduce motion, or full motion. The fixed choices exist because many Linux desktops never set the system signal.
8. **Open.** Per vault: Obsidian (`obsidian://`) or the system default app for `.md` (`xdg-open`). The default is Obsidian when the vault has a `.obsidian` folder. If no handler is registered for `obsidian://` (checked with `xdg-mime query default x-scheme-handler/obsidian`), notes open in the default app and the vault's settings say so in one sentence. No custom command.
9. **Other sections.** Rebuild index per vault; install or remove the launcher entry; an opt-in update check (off by default); About with version, licences and where the index is stored. Launcher install and update are hidden in package-manager builds (see 11). No editable keyboard shortcuts in v1.

Not settled here: settings for browsing files, if any; see [File browsing](13-file-browsing.md).

## Comments

- 2026-11-26: The user added the custom open command question and dropped it: Obsidian or the default `.md` app is enough.

## Amendment (2026-11-27)

Reader gets one setting: "Show related passages" (on by default), mirrored by `Ctrl+\`, which hides the margin and outline. See [Reader margins](15-reader-margins.md).

## Amendment (2026-11-27, Obsidian awareness)

"Open in Obsidian" uses `obsidian://open?path=<absolute path>`, so no vault name is matched. A vault whose folder is not listed in `obsidian.json` also falls back to the default app. See [Obsidian awareness](16-obsidian-awareness.md).
