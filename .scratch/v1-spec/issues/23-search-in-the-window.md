# 23: Search in the window

**What to build:** Open Sought with a vault path and search it. The window shows the left pane with a focused search box and the result list, and a reader showing the selected note as plain text. Typing anywhere goes to the search box, `/` focuses it, up and down move the selection and the reader follows, Enter focuses the reader, Esc goes back. Results update within one frame per keystroke. Look follows `docs/ui-design.md`.

**Blocked by:** 21 (Headless app state, designed twice), 22 (Word search in the engine)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Headless app state tests cover type-anywhere, selection, the reader following, Enter and Esc
- [ ] Results update within one frame per keystroke at 20k notes, measured
- [ ] The list never moves while typing except to show new results
- [ ] Every list row and control has an accessibility role and label
- [ ] Empty-result message shown when nothing matches
- [ ] Screenshot checked against `docs/ui-design.md`
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
