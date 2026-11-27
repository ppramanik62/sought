# 22: Word search in the engine

**What to build:** The engine indexes a vault folder and searches it by words. Scan the folder for `.md` notes, split each into passages at headings with heading paths, write one immutable segment and commit it by atomic manifest rename (ADR 0003), and rank passages with BM25 over title and body (our own `fst` + `roaring` word index, ADR 0002), grouped one row per note by best passage. Verified through tests and the benchmark xtask; no UI yet.

**Blocked by:** 20 (Engine interface, designed twice)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Index lives in a temporary or data folder outside the vault; the vault's bytes and mtimes are unchanged after every test
- [ ] Fixture vaults (small hand-written Markdown folders) and the test harness exist
- [ ] Search returns note rows with best passage, other passages, heading path and excerpt
- [ ] The search path allocates nothing after startup, proven under a global allocator that panics after startup
- [ ] Benchmark xtask times search at 20k and 100k notes (synthetic vaults copied from the evaluation vaults) and records a baseline
- [ ] Each limit touched has a test at the limit and one past it
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
