# 30: Launch rescan and crash safety

**What to build:** The index stays correct across launches and crashes. On launch, compare path, mtime and size; hash differing notes; treat a matching hash at a new path as a rename that reuses passages; commit changes as new segments. Stray files are removed on open, and a background thread merges small segments. A crash at any point leaves the last committed manifest searchable.

**Blocked by:** 23 (Search in the window)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Engine tests: add, edit, delete and rename between launches
- [ ] Crash test: killed between segment flush and manifest rename, the previous manifest is valid and searchable
- [ ] Corrupt manifest or segment handled like a crash, as designed in ticket 20
- [ ] Deterministic simulation: a seeded run of edits, syncs and crashes gives the same search results as a fresh build
- [ ] Merge bounded by the live-segment limit
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
