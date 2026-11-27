# First run

Type: grilling
Status: resolved
Blocked by: 09, 11, 13

## Question

What does someone see between launching Sought for the first time and reading their first search result? The pieces are settled elsewhere; the flow that strings them together is not.

To decide:

1. **Adding the first vault.** Before any vault exists, what fills the window, and how does the folder portal from Settings (09) get opened? What if the chosen folder has no `.md` files, or is huge?
2. **The first index build.** How progress shows without moving anything, and what works while it runs. File browsing (13) works from a directory scan, so reading is available before search is.
3. **Launcher install.** When the `--install` offer appears for a tarball install (11), and when it stays hidden (AUR, Flathub, a binary that isn't user-writable).
4. **Model.** blink-8M is embedded (07), so v1 downloads nothing. Confirm nothing on first run touches the network.
5. **Hand-off.** What the first screen after the build looks like: Search, with suggestions drawn from the vault itself?

Monochrome, no borders, per `docs/ui-design.md`.

## Answer

Resolved by grilling with the user on 2026-11-27.

1. **Empty window.** One sentence and a "Choose a folder" button that opens the XDG folder-picker portal. Above it, a list of Obsidian vaults found in `obsidian.json` (standard path, plus the Flatpak copy at `~/.var/app/md.obsidian.Obsidian/config/obsidian/` and the Snap copy at `~/snap/obsidian/current/.config/obsidian/`). Paths that no longer exist are dropped. Rows are sorted by Obsidian's last-opened time and show the folder name with its parent path muted. No list if no file is found. Choosing a folder or row adds it at once, with no confirm step.
2. **One vault during first run.** A click adds that vault, makes it active and starts its build. The other detected vaults show up again under "Add vault" in Settings.
3. **No folder picker.** When the portal has no FileChooser backend, the call fails straight away. The window then shows one sentence naming the missing package (`xdg-desktop-portal-gtk`, `-gnome` or KDE's) and a path field of our own: it accepts `~`, completes folders with Tab, and runs the same checks as the picker.
4. **Counting scan.** Before indexing, a directory scan counts `.md` files left after the default exclusions. Meanwhile the button area reads "Looking through ~/Notes… 1,204 notes so far" with a "Cancel" link, and typing is ignored. No notes: "No Markdown notes in this folder", and nothing is added. Over 100k notes: one sentence with the count and "Index anyway" / "Choose another folder". Otherwise the build starts without asking.
5. **During the build.** The tree appears and the vault's most recently modified note opens in the reader as soon as the scan finishes. The left pane stays in Search (13). Search runs on the segments committed so far, and results say "Searching 3,400 of 20,000 notes". Results re-run only on the next keystroke, never on a commit, and once more when the build finishes if the box still holds a query, keeping the selected row if it's still there. Progress is one muted line at the foot of the left pane ("Indexing 3,400 of 20,000 notes"), with no bar and nothing that moves.
6. **End of the build.** The line disappears and the placeholder becomes "Search 20,000 notes". No toast, no checkmark.
7. **Quit mid-build.** The next launch's rescan finds the notes still missing from the manifest and indexes only those. The progress line comes back and the last open note reopens. Nothing restarts or asks.
8. **Notes that can't be indexed.** Unreadable files are skipped. Invalid UTF-8 is decoded lossily. Files over a size cap (about 5 MB, to tune) appear in the tree and open in the reader but aren't indexed. The vault's status in Settings says "3 notes skipped" and expands to the paths and reasons. First run says nothing about them.
9. **Launcher offer.** For a tarball install, once the first build has started: one line at the foot of the left pane, "Add Sought to your app launcher", with "Install" / "Not now". "Not now" hides it for good, and Settings keeps the button. It never shows when the binary's path isn't user-writable (AUR) or when `~/.local/share/applications/io.github.ppramanik62.Sought.desktop` already exists.
10. **Update offer.** The same spot, after the launcher offer is answered, never both at once: "Check for updates once a day?" with "Yes" / "No". Ignored counts as No. Hidden in package-manager builds.
11. **Network.** Nothing on first run touches the network unless the user says Yes to the update offer. blink-8M is embedded (07).
12. **Hand-off.** No suggested searches or help page. The reader shows the most recently modified note, the search box is focused, and the placeholder gives the note count. From then on, launches look like every later launch (13).

