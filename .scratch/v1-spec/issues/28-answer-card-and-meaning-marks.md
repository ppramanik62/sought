# 28: Answer card and meaning marks

**What to build:** Results show why they matched by meaning, and strong queries get an answer. The sentences of a shown passage closest to the query are marked amber. An answer card above the list quotes the 1 to 3 closest sentences from the top 3 passages and at most 2 notes, each linking to its note and heading. It shows only when the top result has a word match and its best sentence clears a threshold, appears after the meaning pause, and stays dimmed in place while typing, never pushing the list.

**Blocked by:** 27 (Meaning search)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] More queries labelled with `heading` in the evaluation set, still passing `check.py`'s rules
- [ ] Threshold set by measurement: the card appears for at least half of `heading` queries and is right when it does; method and number recorded
- [ ] Headless state tests: card dims while typing, never moves the list, replaced by the next full result
- [ ] Clicking a card citation opens that passage
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
