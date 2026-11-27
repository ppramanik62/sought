# 36: File tree and Files mode

**What to build:** Any note can be read from a file tree. A `Files | Search` toggle (and `Ctrl+E`) switches the left pane; the tree shows the active vault with the index's exclusions, folders first, natural case-insensitive order, no `.md`, Markdown-less folders hidden, virtualized, built from a directory scan; arrows move the reader (one run of presses is one trail entry), → and ← expand and collapse, Enter focuses the reader, Ctrl+Enter opens outside; printable keys switch to Search; switching to Files reveals the open note once; a context menu (Open in, Copy path, Show in file manager) and Collapse all; live updates keep the selection.

**Blocked by:** 23 (Search in the window), 31 (Live file watching)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Headless state tests for every key and the trail-entry rule
- [ ] Tree available before the first build ends
- [ ] Rows have accessibility roles and labels
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
