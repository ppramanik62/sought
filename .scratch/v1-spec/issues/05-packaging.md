# Packaging on Linux and macOS

Type: research
Status: resolved

## Question

How does a Rust GPU desktop app ship on Linux and macOS? Cover the macOS app bundle, signing and notarization, Flatpak versus AppImage versus distro packages on Linux, how the chosen formats affect startup time and where the index and model files live, and whether a model of 30 to 150 MB should be bundled or downloaded on first run.

## Answer

- macOS: ship a `.app` in a DMG. Passing Gatekeeper needs a Developer ID signature, the hardened runtime and notarization, which requires the Apple Developer Program (99 USD/year). Individuals can't get a fee waiver. All of it can run from Linux CI with `rcodesign`.
- An unsigned or ad-hoc build runs, but since Sequoia users must click Open Anyway in System Settings > Privacy & Security (Control-click no longer works). Homebrew no longer accepts casks that fail Gatekeeper.
- Linux: Flathub as the main launcher-integrated channel (`--device=dri`, Wayland plus fallback X11, `--filesystem=home:ro`), plus a Zed-style tarball with a `.desktop` file. Skip AppImage: no launcher entry by default, needs FUSE 2, and pays a mount on every launch.
- Startup: the format costs a few ms to low tens of ms (estimate). The real risk to 200 ms is loading the model or index before the window. On macOS, measure the second launch, because Gatekeeper checks the first.
- Paths: XDG dirs on Linux (Flatpak redirects them to `~/.var/app/<id>/`). On macOS use `~/Library/Application Support/<bundle-id>`, excluded from backup. Never write inside the bundle.
- Model (recommendation): download on first run after the user approves, verify against a pinned SHA-256, host on GitHub Releases. Word search works until it arrives. Bundle only if the chosen model is under about 30 MB.

Findings: [research/packaging.md](../research/packaging.md)

## Amendment (2026-11-26)

The user narrowed v1 to Linux only, shipped as a single executable file. macOS is out of scope for v1 because there is no Mac to test on. The macOS, DMG and Flathub recommendations above no longer apply; the follow-up question is [Single-executable Linux release](10-single-executable.md).

## Amendment (2026-11-26, later)

The single-executable requirement was dropped. The Linux parts of this answer (Flathub plus a tarball, XDG folders, first-run model download) apply again as suggestions; macOS stays out of scope.
