# 40: Appearance and behaviour settings

**What to build:** The remaining settings work. Theme (follow system, light, dark); app zoom with `Ctrl+=`, `Ctrl+-`, `Ctrl+0`, remembered; motion (follow system, reduce, full); Open per vault in Obsidian or the default `.md` app, defaulting to Obsidian when the vault has `.obsidian`, falling back with one sentence when no `obsidian://` handler exists or the vault isn't in `obsidian.json`; "Show related passages"; a read-only Meaning search line; rebuild index per vault; About with version, licences and the index location.

**Blocked by:** 39 (Settings pane and multiple vaults)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Each setting applies instantly and survives a restart
- [ ] Open-in fallbacks tested
- [ ] No animation on frequent actions; motion setting respected
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
