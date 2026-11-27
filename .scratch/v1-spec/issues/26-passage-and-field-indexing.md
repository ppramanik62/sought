# 26: Full passage and field indexing

**What to build:** Notes are indexed the way ticket 07, 08 and 16 decided. Long sections split at paragraph breaks (about 200 words), short ones merge; frontmatter title, alias and aliases (any case) feed the title field, tags the heading field, other keys stored filter-only; BM25F weights title x3, path x2 (heading path inside it), aliases x3, body x1; links indexed as their displayed text; comments and Dataview not indexed; code words-only; embedded text never indexed into the host; unreadable files skipped, invalid UTF-8 decoded lossily, files over the size cap shown but not indexed, each skip recorded with its reason.

**Blocked by:** 23 (Search in the window)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Engine tests for each rule on fixture vaults, including malformed frontmatter and odd key case
- [ ] Result rows show title and heading path from the new fields
- [ ] Skipped-notes operation returns paths and reasons
- [ ] Evaluation gate run: word-only numbers recorded against ticket 08's field-weight figures
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
