# 38: First run and vault onboarding

**What to build:** A new user gets from an empty window to searching. The empty window lists Obsidian vaults from `obsidian.json` (native, Flatpak and Snap paths; missing ones dropped; sorted by last opened) beside "Choose a folder" (XDG folder-picker portal, with a typed-path field and one sentence naming the missing package when there is no backend). A counting scan refuses folders with no notes and asks above 100k. The tree and the most recently modified note appear when the scan ends; search runs on committed segments with "Searching N of M notes"; results re-run only on a keystroke or when the build ends; progress is one muted line; quitting mid-build resumes.

**Blocked by:** 30 (Launch rescan and crash safety)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Headless state tests for every first-run state, including the re-run rule keeping the selected row
- [ ] Hard ceiling on notes per vault enforced, distinct from the 100k warning
- [ ] Nothing touches the network
- [ ] Skipped notes not mentioned during first run
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
