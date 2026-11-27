# Release format

Type: grilling
Status: resolved
Blocked by: 05, 10

## Question

How does v1 reach users on Linux: which channels, which architectures, how it installs onto the launcher, how it updates, and which glibc it needs?

## Answer

Resolved by grilling with the user on 2026-11-26. Builds on [Packaging](05-packaging.md) and [Single-executable Linux release](10-single-executable.md).

1. **Channels.** A release tarball and an AUR `<name>-bin` package in v1. Flathub after v1: its sandbox can't watch vaults outside home without the document portal, whose FUSE mount doesn't reliably pass inotify events (not measured here; check before Flathub work). v1 needs no network, since blink-8M is embedded and there is no ONNX Runtime.
2. **Architectures.** x86_64 only. aarch64 waits until someone can test it.
3. **App ID.** `io.github.<owner>.<Name>`, used for the `.desktop` file, the Wayland app_id and the XDG folders. The name comes from [Name](12-name.md) and must be fixed before the spec, because changing it later moves every user's config and index.
4. **Tarball.** `<name>-<version>-x86_64-linux.tar.gz` holds the binary, `LICENSE` and a third-party licence file; the `.desktop` template and icons are built into the binary. `<name> --install` copies it to `~/.local/bin` and writes `~/.local/share/applications/<id>.desktop` and hicolor icons, the same action as the Settings button. `--uninstall` reverses it and keeps config and indexes unless `--purge` is given. An `install.sh` for the `curl … | sh` one-liner downloads the release, checks its SHA-256, then runs `--install`.
5. **Updates.** Off by default, offered once on first run, switchable in Settings. When on: at most one daily GET of a `latest.json` release asset after the window shows. A new version appears as one sentence in Settings and at the foot of the left pane, with "Update to x.y", which downloads, checks the SHA-256, replaces the `~/.local/bin` copy and asks for a restart. No background process.
6. **Package-manager builds.** One binary for every channel. If its own path isn't writable by the user (such as `/usr/bin`), it hides self-update and launcher install, and Settings says "Updates come from your package manager." The AUR package repackages the release tarball.
7. **glibc.** Floor 2.35, built in an `ubuntu:22.04` container, with a CI `readelf -V` check. Before each release, smoke-test launch, add a vault, search and open a note on Ubuntu 22.04 and 24.04, current Fedora and Arch.
