# 27: Meaning search

**What to build:** Search finds notes by meaning. blink-8M is compiled into the binary and loaded on a thread from the start of `main`; passages are embedded as "title > heading path", a blank line, then the text; int8 vectors live in the same segments as postings; a flat scan with full-precision re-scoring of the top 100 gives the meaning side; rank fusion (1/(10 + rank), summed) blends it with the word side. Meaning embeds only completed words. Each row shows the two-part words/meaning meter.

**Blocked by:** 24 (Evaluation gate), 26 (Full passage and field indexing)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Evaluation gate turned on and passing all ticket 08 targets on held-out scores
- [ ] Search runs word-only until the model is attached, with no visible pending state
- [ ] Completed-word rule (space or about 300 ms pause) tested in the headless state with time as an event
- [ ] Binary first pass switches on above its passage threshold; keystroke path at 100k notes measured and within one frame
- [ ] Keystroke path still allocation-free
- [ ] Segment vectors get paired assertions (before writing, after reading)
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
