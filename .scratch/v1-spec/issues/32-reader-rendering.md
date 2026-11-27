# 32: Reader rendering

**What to build:** The reader renders notes properly. Full Markdown in Inter, code in the system monospace font; title from frontmatter `title` else the filename, with a matching leading H1 not repeated; aliases as one muted line; a collapsed Properties row remembered across notes; malformed YAML as a raw code block; quiet callouts with foldable ones collapsed; neutral-grey `==highlights==`; hidden comments and block IDs; Dataview blocks labelled; images inline, capped at the text width; the opened passage on a raised surface. The note is read from disk, never from the index.

**Blocked by:** 26 (Full passage and field indexing)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Markdown walked without recursion, with a bounded nesting depth
- [ ] Fixture notes covering each syntax rendered and screenshot-checked against `docs/ui-design.md`
- [ ] Headings and blocks expose accessibility roles
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
