# 21: Headless app state, designed twice

**What to build:** The headless app state's shape, decided before any UI code. Two designs are sketched (for example a reducer over events, against state objects with methods) and the user picks one. The result is the event list (keys, results, related results, file changes, build progress, model ready, theme change, window width, time) and the view model the GPUI views render, with doc comments and empty bodies.

**Blocked by:** 20 (Engine interface, designed twice)

**Status:** ready-for-human

Spec: [spec.md](../spec.md)

- [ ] Both sketches and the comparison are written down, with the user's choice and why
- [ ] Every behaviour the spec gives the app state has a home: focus and type-anywhere, left-pane mode, selection, reading trail, completed-word rule, result re-run rule, answer-card dimming, current passage and related debounce, breakpoints, panels, first-run offers, per-vault state
- [ ] Time is an input event, so timing rules can be tested deterministically
- [ ] GPUI views only render the view model and turn input into events; no behaviour lives in them
- [ ] Where per-vault UI state and zoom are persisted is decided (data folder, not the TOML config)
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
