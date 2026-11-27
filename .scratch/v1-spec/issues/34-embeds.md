# 34: Embeds

**What to build:** Embeds render inline. `![[note]]` and `![[note#heading]]` show as a quoted block with a hairline rule and a clickable source line, one level deep (deeper embeds become links); `![[note#^id]]` shows that passage; image embeds follow `|width` capped at the text measure; PDF, audio and video embeds show one row that opens in the default app; missing targets look like unresolved links.

**Blocked by:** 33 (Links and the reading trail)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Embed depth limit enforced and tested
- [ ] Embedded text confirmed not indexed into the host note
- [ ] Screenshot-checked against `docs/ui-design.md`
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
