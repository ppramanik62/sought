# 29: Tag search

**What to build:** `#tag` in a query filters to notes with that tag in frontmatter `tags` or in the body; nested tags match their parent; other words rank inside the filter; `#tag` alone lists tagged notes newest first. Body tags follow ticket 16's rules (a non-digit character needed; `#` inside a word or starting a heading is not a tag).

**Blocked by:** 26 (Full passage and field indexing)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Engine tests for frontmatter tags, body tags, nested tags and non-tags
- [ ] Tag-only queries sort newest first
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
