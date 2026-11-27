# 39: Settings pane and multiple vaults

**What to build:** Settings opens in place of the reader (button or `Ctrl+,`; Esc back) as one scrolling page backed by one TOML config file, applied and saved instantly, hand edits picked up while running, an unreadable file falling back to defaults with one sentence. Vaults can be added, removed (index only, never the vault), reconnected after a move and renamed; each shows its note count, index status, skipped notes and the watch-limit notice; exclusions are hidden folders plus Obsidian's excluded files plus per-vault globs. A vault switcher at the foot of the left pane restores each vault's own state.

**Blocked by:** 38 (First run and vault onboarding)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Config reloads batched, not handled per event
- [ ] Removing a vault provably leaves the vault folder untouched
- [ ] Headless state tests for per-vault state restore
- [ ] TOML dependency justified
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
