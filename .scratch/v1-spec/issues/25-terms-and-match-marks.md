# 25: Full term handling and match marks

**What to build:** Search tolerates how people type. Terms are lowercased, Unicode-normalised and diacritic-folded; split on word boundaries with code identifiers split into parts; Snowball-stemmed with exact forms kept; the last typed word matches as a prefix; words of 5+ letters tolerate one edit. Result rows mark matched words, with exact matches, word forms and close spellings styled differently.

**Blocked by:** 23 (Search in the window)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Engine tests for each rule, including invalid and edge input (empty, very long, non-Latin, mixed identifiers)
- [ ] Exact matches outrank stem and typo matches
- [ ] Marks: exact with a wash, word forms plain, close spellings dotted, in the word-match accent
- [ ] Query length limit enforced and tested
- [ ] Keystroke path still allocation-free and within one frame at 20k notes
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
