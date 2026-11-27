# 33: Links and the reading trail

**What to build:** Links work and you can retrace your path. Wiki links and relative Markdown links resolve like Obsidian (exact path, then filename case-insensitively, nearest folder then shortest path wins; `#heading` and `#^id` to passages); click follows in the reader, Ctrl+click opens in Obsidian or the default app, unresolved links are muted with a dotted underline and tooltip, `https://` links open through `xdg-open`. A back/forward trail (`Alt+←/→` and reader-bar buttons) records followed links and citations; a new search result starts a new trail.

**Blocked by:** 32 (Reader rendering)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Engine tests for every resolution rule, including `[[alias]]` left unresolved and links outside the vault
- [ ] Headless state tests for trail push, back, forward and new-trail rules
- [ ] Opening in Obsidian uses `obsidian://open?path=` with the fallback rules from ticket 16
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
