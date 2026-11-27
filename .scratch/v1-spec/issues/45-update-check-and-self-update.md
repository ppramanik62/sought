# 45: Opt-in update check and self-update

**What to build:** Updates for tarball users who opt in. Offered once on first run after the launcher offer, off by default, switchable in Settings. When on: at most one daily GET of a `latest.json` release asset after the window shows; a new version appears as one sentence in Settings and at the foot of the left pane; "Update to x.y" downloads, checks the SHA-256, replaces the `~/.local/bin` copy and asks for a restart. Hidden with "Updates come from your package manager." when the binary isn't user-writable.

**Blocked by:** 40 (Appearance and behaviour settings), 44 (Release pipeline)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] No network request unless opted in, tested
- [ ] Hash mismatch refuses the update
- [ ] HTTP dependency (or a `curl` child process) justified
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
