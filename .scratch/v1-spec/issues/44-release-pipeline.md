# 44: Release pipeline

**What to build:** A release can be cut and installed. CI builds `sought-<version>-x86_64-linux.tar.gz` (binary, `LICENSE`, third-party licences) in `ubuntu:22.04`; an `install.sh` downloads it, checks its SHA-256 and runs `--install`; an AUR `sought-bin` package repackages the tarball. Human: the four-distro smoke test, launch-time check and Orca speech check before release.

**Blocked by:** 41 (Startup sequence and launch time), 43 (Install, uninstall and the launcher offer)

**Status:** ready-for-human

Spec: [spec.md](../spec.md)

- [ ] glibc floor 2.35 checked in CI
- [ ] `install.sh` refuses a mismatched hash
- [ ] Smoke test on Ubuntu 22.04, 24.04, current Fedora and Arch: launch, add a vault, search, open a note
- [ ] Launch time measured against the targets; Orca reads the result list, tree, reader and margin
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
