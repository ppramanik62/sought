# 42: Narrow windows and the shortcut list

**What to build:** Sought works in narrow and tiled windows, and its keys are discoverable. Below 1180 px the margin opens as a side sheet from a "Related" button (Esc closes); below 900 px search and reading are two screens with Esc back, Files taking the list's screen. `Ctrl+/` lists every shortcut in the reader pane, and tooltips show them.

**Blocked by:** 35 (Related passages margin), 36 (File tree and Files mode)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Headless state tests at each breakpoint with width as an event
- [ ] Every shortcut in the spec appears in the list
- [ ] Screenshots at each breakpoint checked against `docs/ui-design.md`
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
