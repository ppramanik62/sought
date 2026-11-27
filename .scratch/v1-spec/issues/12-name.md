# Name

Type: task
Status: resolved
Blocked by: 11

## Question

What is the app called? The name sets the command, the launcher label, the AUR package and the `io.github.<owner>.<Name>` app ID. It must be free on GitHub, crates.io and the AUR, not clash with an existing Linux command or app, and read well as both a command and a label.

## Comments

- 2026-11-26: A first availability check: on crates.io sift, trawl, quarry, fathom, inkling, rummage, delve, vellum, lodestar, burrow, skim, unearth, ferret and folio are all taken; kenning is free on crates.io but has two AUR matches. `delve` and `skim` are Arch repo packages. Paused before a second round of candidates.
- 2026-11-27: Second round, using crates.io, the AUR, the Arch repos, local commands and the most-starred GitHub repo with each name. Plain English words are almost all taken on crates.io: glean, winnow, dowse, plumb, sounding, verso, quire, colophon, scholia, gloss, rubric, marginalia, lantern, cairn, waymark, kestrel, nook, alcove, tessel, lectern, lectio, octavo, quarto, scriptorium. `recto` is free on crates.io but 29 AUR hits and rector (10k stars). Free but rejected: margent (an active macOS Markdown review app), lectrix (an active PDF editor), lumenote and quillon (note apps), foliant (a docs tool, 177 stars), gleanery (an information-gathering app). Free with no conflicting project: lucerna, noteglass, leafwise, inkwick, vaultlight, parchly, readwell, pagewise. Checker script: re-runnable, takes names as arguments.
- 2026-11-27: Third round, simpler names on request. Taken on crates.io: lumo, lumi, nota, vela, mira, noto, pith, gist, hunt, trove, riffle, spyglass, glint, hark, noted, nosy, jotter, seekr, recall. `found` is free there but has 34 AUR matches; `kenn` has 3; `notely` clashes with a voice-notes app (832 stars). Free with no conflicting project: sought, skry, notespot, findnote, peeknote, seenote, notescope.

## Answer

**Sought.** Picked by the user from the third round.

- Command and binary: `sought`. Launcher label: "Sought".
- AUR package: `sought-bin` (ticket 11). Free, as is `sought`.
- App ID: `io.github.ppramanik62.Sought`, with the repo at `github.com/ppramanik62/sought` (free).
- Data folders: `$XDG_DATA_HOME/sought/`, `$XDG_CONFIG_HOME/sought/` (ticket 07's `<app>`).
- Checked 2026-11-27: free on crates.io, no AUR or Arch repo package, no existing command; the only GitHub project with the name is a 2-star repo with nothing in common.
