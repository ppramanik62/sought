# 43: Install, uninstall and the launcher offer

**What to build:** `sought --install` copies the binary to `~/.local/bin` and writes the launcher entry and hicolor icons (built into the binary); `--uninstall` reverses it and keeps config and indexes; `--purge` removes those too. For a tarball install, one offer at the foot of the left pane once the first build starts, dismissible for good; never shown when the binary's path isn't user-writable or the entry already exists. Settings has the same button.

**Blocked by:** 38 (First run and vault onboarding)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] CLI tests against a temporary HOME check files appear and disappear
- [ ] Non-writable binary path hides launcher install, tested
- [ ] Offers shown one at a time
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
