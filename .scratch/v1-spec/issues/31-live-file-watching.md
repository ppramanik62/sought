# 31: Live file watching

**What to build:** Changes made while Sought is open show up. A file watcher (the `notify` crate or raw inotify, whichever is justified) feeds changes to the engine, committed about every 300 ms. The open note reloads in place keeping its scroll, a renamed open note is followed, a deleted one stays with "This note was deleted". If the watch limit runs out, rescan on window focus and record the notice for Settings.

**Blocked by:** 30 (Launch rescan and crash safety)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Watcher events batched with a bounded queue; the engine never reacts per event
- [ ] Headless state tests for reload in place, rename followed, delete notice
- [ ] Watch-limit fallback tested
- [ ] Dependency choice justified
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
