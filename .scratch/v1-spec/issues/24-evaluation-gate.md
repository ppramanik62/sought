# 24: Evaluation gate

**What to build:** An xtask that scores the engine on the three pinned evaluation vaults and their 105 queries, so ranking work has a gate. It first reproduces `check.py`'s BM25-over-whole-notes floor, then scores the engine with held-out (leave-one-vault-out) numbers against ticket 08's targets.

**Blocked by:** 22 (Word search in the engine)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Fetches the pinned vaults like `fetch.sh` (never committed) and validates queries like `check.py`
- [ ] Reproduces `check.py`'s BM25 floor within rounding
- [ ] Reports nDCG@10, keyword R@10, keyword nDCG@10 per vault and no-overlap R@10
- [ ] Fails when a target from ticket 08 is missed; the targets stay off until meaning search (ticket 27) lands
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
