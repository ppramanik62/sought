# 35: Related passages margin

**What to build:** The reader margin shows related passages for what is being read. The current passage is the one at the reading line (about a third down); a lookup runs off the UI thread after about 150 ms of stillness, cancelling any running one; candidates come from blink-8M neighbours and a 12-rarest-term BM25 query, each with its own cut-off, fused by rank fusion, at most 5; same-note passages hidden, trail notes muted. Each row shows title, heading path and closest sentence; the outline sits below, marking the current section. `Alt+R` focuses the list; `Ctrl+\` and a setting hide the margin.

**Blocked by:** 27 (Meaning search), 32 (Reader rendering)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Both cut-offs set by measurement on the evaluation vaults; method and numbers recorded
- [ ] Headless state tests: debounce with time as an event, old list kept until the new one arrives, cancelled lookups
- [ ] Lookup allocation-free; worst case at 100k notes measured
- [ ] Results cached per passage, dropped when the manifest changes
- [ ] Empty state text shown when nothing qualifies
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
