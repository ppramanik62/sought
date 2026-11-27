# 37: Ctrl+P note finder

**What to build:** `Ctrl+P` opens a fuzzy note finder at top centre over path (filename weighted), title and aliases. Empty shows recent notes; rows show filename, muted folder and marked letters; arrows or `Ctrl+N/P` move, Enter opens and adds to the trail, Ctrl+Enter opens outside, Esc restores focus; no match offers a full search on Enter.

**Blocked by:** 26 (Full passage and field indexing)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Answers within one frame at 100k notes, measured; allocation-free
- [ ] Engine tests for fuzzy ranking
- [ ] Headless state tests for keys and focus restore
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
