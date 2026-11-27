# Packaging on Linux and macOS

Research for ticket `issues/05-packaging.md`. Checked 2026-11-26. Every fact carries a source link. Anything marked **Estimate** is my judgment, not a sourced fact. The recommendation is in its own section at the end.

## macOS

### The app bundle

- A Mac app is a directory `MyApp.app/Contents/` holding `Info.plist`, `MacOS/` (the executable, required) and `Resources/`. [Bundle Programming Guide](https://developer.apple.com/library/archive/documentation/CoreFoundation/Conceptual/CFBundles/BundleTypes/BundleTypes.html)
- The bundle is read-only at runtime. Writing into it breaks the signature and stops the app launching. Bundled resources can be read but not written. [File System Programming Guide](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html)
- Gatekeeper "opens apps from randomized, read-only locations" (App Translocation) when they are run from where they were downloaded. [Apple Platform Security: Gatekeeper](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web)

### Signing and notarization

- On Apple silicon every executable must be signed to run at all. An ad-hoc signature (no identity) is enough to run, but "binaries signed this way cannot pass through Gatekeeper." The toolchain applies ad-hoc signatures automatically. [Big Sur Universal Apps release notes](https://developer.apple.com/documentation/macos-release-notes/macos-big-sur-11_0_1-universal-apps-release-notes)
- To pass Gatekeeper for software downloaded from the web you need a Developer ID certificate, which only the Account Holder of an Apple Developer Program team can create. [Developer ID](https://developer.apple.com/developer-id/)
- Since macOS 10.15, all Developer ID software built after 1 June 2019 must be notarized. Notarization needs: a Developer ID Application certificate, the hardened runtime, a secure timestamp, and no `get-task-allow` entitlement. Submission uses `notarytool`. `altool` stopped being accepted on 1 November 2023. The ticket can be stapled to the app or DMG. [Notarizing macOS software before distribution](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)
- Notarization is an automated scan. It is not App Review. [same page](https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution)
- **Cost:** the Apple Developer Program is 99 USD per membership year. [What's included](https://developer.apple.com/programs/whats-included/) Fee waivers exist only for legal-entity nonprofits, accredited schools and government bodies. They exclude "an individual, sole proprietor, or single-person business," and open-source projects are not a category. [Fee waivers](https://developer.apple.com/help/account/membership/fee-waivers)
- Signing and notarizing can run from Linux CI. `rcodesign` (the pure-Rust `apple-codesign` project) ships Linux musl binaries and notarizes and staples using an App Store Connect API key. [apple-codesign getting started](https://gregoryszorc.com/docs/apple-codesign/main/apple_codesign_getting_started.html)

### What an unsigned (ad-hoc) build means for users

- Since macOS Sequoia (15), Control-click no longer overrides Gatekeeper for software that "isn't signed correctly or notarized." Users must go to System Settings > Privacy & Security. [Apple developer news, Aug 2024](https://developer.apple.com/news/?id=saqachfa)
- The current user steps: try to open the app, open System Settings > Privacy & Security, click **Open Anyway**, then click **Open** at the second prompt. After that the app is saved as an exception. Apple warns this exposes the Mac to malware. [Apple Support 102445](https://support.apple.com/en-us/102445)
- **Homebrew drops it too.** Homebrew 5.0.0 deprecated casks that fail Gatekeeper checks. The 6.0.0 notes (June 2026) say they "remain on track to be disabled in September 2026." [Homebrew 6.0.0](https://brew.sh/2026/06/11/homebrew-6.0.0/), [Homebrew 5.0.0](https://brew.sh/2025/11/12/homebrew-5.0.0). Casks must "pass Homebrew's Gatekeeper checks" and "must not require … Gatekeeper to be disabled or bypassed." [Acceptable Casks](https://docs.brew.sh/Acceptable-Casks). So as of today an un-notarized build cannot be a Homebrew cask. Note: I did not confirm that the September 2026 disabling actually happened. The policy page alone already rules out new unsigned casks.

### How Zed does it

- Zed's `script/bundle-mac` signs with `codesign --deep --force --timestamp --options runtime`, builds a DMG with `hdiutil`, notarizes with `notarytool submit --wait` and staples the DMG. Without credentials it falls back to an ad-hoc signature (`--sign -`) and an unsigned, un-notarized DMG. [zed script/bundle-mac](https://github.com/zed-industries/zed/blob/main/script/bundle-mac)
- Zed keeps its data in `~/Library/Application Support/Zed/` on macOS. [Zed docs: configuring](https://zed.dev/docs/configuring-zed)

## Linux

### Options

| Format | Launcher entry | Sandbox | Updates | Notes |
|---|---|---|---|---|
| Tarball + `.desktop` (Zed's official way) | Yes, once the `.desktop` file is installed to `~/.local/share/applications` | None | The app or its install script | Zed ships `zed.app/` with `bin/`, `libexec/`, `lib/` (bundled non-system `.so`s), icons and a `.desktop` file, installed by `curl https://zed.dev/install.sh \| sh`. [bundle-linux](https://github.com/zed-industries/zed/blob/main/script/bundle-linux), [Zed Linux docs](https://zed.dev/docs/linux) |
| Flatpak (Flathub) | Yes | bubblewrap namespaces and bind mounts, seccomp. [Flatpak under the hood](https://docs.flatpak.org/en/latest/under-the-hood.html) | Flathub | Details below |
| AppImage | **No** by default. Needs `appimaged` or AppImageLauncher. [Running AppImages](https://docs.appimage.org/user-guide/run-appimages.html) | None | Manual or AppImageUpdate | Needs FUSE 2 (`libfuse2`, `libfuse2t64` on Ubuntu 24.04+). Without it the user sees "AppImages require FUSE to run." The fallback, `--appimage-extract-and-run`, is "pretty expensive." [AppImage FUSE](https://docs.appimage.org/user-guide/troubleshooting/fuse.html) |
| Distro packages (`.deb`, AUR, Nix…) | Yes | None | Distro | `cargo-deb` builds `.deb`s from `Cargo.toml`. [cargo-deb](https://github.com/kornelski/cargo-deb). Zed leaves these to the community, and the docs say they "are not official packages." [Zed Linux docs](https://zed.dev/docs/linux) |

Zed's Linux bundle script has no Flatpak manifest and no AppImage step. [bundle-linux](https://github.com/zed-industries/zed/blob/main/script/bundle-linux). Zed's docs list Flathub `dev.zed.Zed` as a third-party package and don't mention AppImage or Snap. [Zed Linux docs](https://zed.dev/docs/linux)

### Flatpak details that matter here

- **Build:** Flathub builds have no network access, and every dependency must be a declared source. [Flathub requirements](https://docs.flathub.org/docs/for-app-authors/requirements). For Rust, `flatpak-cargo-generator` turns `Cargo.lock` into such sources. [flatpak-builder-tools/cargo](https://github.com/flatpak/flatpak-builder-tools/tree/master/cargo). Zed's Flathub manifest repackages the official release tarballs instead of building from source. [flathub/dev.zed.Zed](https://github.com/flathub/dev.zed.Zed/blob/master/dev.zed.Zed.yaml)
- **App ID:** must match the MetaInfo ID, and verification requires the project to control the domain (or a code-hosting namespace). [Flathub requirements](https://docs.flathub.org/docs/for-app-authors/requirements)
- **GPU and display:** `--device=dri` is "necessary for GL". Wayland-capable apps should use `--socket=wayland` plus `--socket=fallback-x11`. [Sandbox permissions](https://docs.flatpak.org/en/latest/sandbox-permissions.html). Zed uses `--device=dri`, `--socket=wayland`, `--socket=fallback-x11`, `--share=network` and `--filesystem=home`. [Zed manifest](https://github.com/flathub/dev.zed.Zed/blob/master/dev.zed.Zed.yaml)
- **Reading vaults:** two routes. (a) A static permission. The docs advise avoiding full home access and using `:ro` wherever possible. [Sandbox permissions](https://docs.flatpak.org/en/latest/sandbox-permissions.html), [command reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html). (b) The file chooser portal, where selecting a folder "implicitly grants" access. Flathub wants portals over static permissions where they exist. [Flathub requirements](https://docs.flathub.org/docs/for-app-authors/requirements). `--filesystem=home:ro` fits a read-only app. **Estimate:** portal-granted folders are reached through the document portal's FUSE mount. Walking 100k files through that path is likely slower than a direct bind mount. This is unmeasured.
- **Model download at runtime** needs `--share=network`. The docs warn it also exposes host abstract Unix sockets. [Sandbox permissions](https://docs.flatpak.org/en/latest/sandbox-permissions.html). An alternative is `extra-data`: files "downloaded and verified by the client when the app is installed" into `/app/extra`. [command reference](https://docs.flatpak.org/en/latest/flatpak-command-reference.html). Flathub reserves `extra-data` for non-redistributable sources. [Flathub requirements](https://docs.flathub.org/docs/for-app-authors/requirements)
- **Data location:** Flatpak always sets `XDG_DATA_HOME`, `XDG_CACHE_HOME` and `XDG_CONFIG_HOME` to `~/.var/app/<app-id>/{data,cache,config}`, overriding host values. [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html). An app that resolves paths through XDG lands in the right place both inside and outside the sandbox without special cases.
- **No size limit** is stated in Flathub's requirements. [Flathub requirements](https://docs.flathub.org/docs/for-app-authors/requirements)

## Startup time (target: window under 200 ms)

- **Flatpak:** I found no rigorous benchmark. One anecdotal measurement put `bwrap` around a trivial `ls` at about 8 ms against about 3 ms bare. [jvns: notes on bubblewrap](https://www.jvns.ca/blog/2022/06/28/some-notes-on-bubblewrap/). A Launchpad report measured fish startup at about 9 ms bare and about 21 ms with flatpak's shell integration installed (a 10 ms timer, so coarse). [Launchpad #2073306](https://bugs.launchpad.net/bugs/2073306). **Estimate:** 5 to 20 ms of steady-state launch overhead, plus a slower first launch.
- **AppImage:** mounts a squashfs image on every launch through FUSE, and the extract-and-run fallback is "pretty expensive." [AppImage FUSE](https://docs.appimage.org/user-guide/troubleshooting/fuse.html). **Estimate:** tens of ms for a small image, more if the bundle includes the model, because the whole image is mounted and integrity work scales with size.
- **Tarball / distro package:** no wrapper. Launch cost is the binary's own.
- **macOS:** Gatekeeper checks software "the first time it's opened." [Apple Platform Security](https://support.apple.com/guide/security/gatekeeper-and-runtime-protection-sec5599b66df/web). **Estimate:** the first launch after download can take well over 200 ms, because of signature verification and the notarization lookup if the ticket isn't stapled. Later launches are not affected. Measure the 200 ms target on second launch.
- **What matters more (Estimate):** the format adds single-digit to low tens of ms. Loading a 30 to 150 MB model or opening the index before showing the window would cost far more. Show the window first, then memory-map the index and load the model off the UI thread. This is the same concern as the map's "Startup sequence" item.

## Where the index and model files live

| | Linux native | Linux Flatpak | macOS |
|---|---|---|---|
| Index per vault (re-creatable, costly) | `$XDG_DATA_HOME/<app>` or `$XDG_CACHE_HOME/<app>` | `~/.var/app/<id>/data` or `/cache` | `~/Library/Application Support/<bundle-id>/` or `~/Library/Caches/<bundle-id>/` |
| Downloaded model | `$XDG_DATA_HOME/<app>/models` | `~/.var/app/<id>/data/models` | `~/Library/Application Support/<bundle-id>/models` |
| Bundled model (if bundled) | next to the binary, read-only | `/app/share/...`, read-only | `Contents/Resources/`, read-only |

Sources: XDG defaults are `~/.local/share`, `~/.cache` and `~/.local/state`. [XDG Base Directory spec](https://specifications.freedesktop.org/basedir/latest/). The Flatpak overrides come from [Flatpak conventions](https://docs.flatpak.org/en/latest/conventions.html). Rust's `directories::ProjectDirs` resolves exactly these paths. [docs.rs directories](https://docs.rs/directories/latest/directories/struct.ProjectDirs.html)

macOS trade-off: `Caches` is meant for files the app "can re-create easily," and "the system may delete the Caches/ directory to free up disk space." `Application Support` is for app data, in a subdirectory named after the bundle ID. Re-creatable or downloadable files there should be excluded from backup with `NSURLIsExcludedFromBackupKey`. [File System Programming Guide](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/FileSystemProgrammingGuide/FileSystemOverview/FileSystemOverview.html). An index for 100k notes is re-creatable but slow to rebuild, so it fits `Application Support` with backup exclusion better than `Caches`.

## Bundle or download the 30 to 150 MB model

| | Bundle | Download on first run |
|---|---|---|
| Works offline from install | Yes | No (word search still works until the model arrives) |
| Network policy | None at all | One approved download, as the map already allows |
| Installer size | +30 to 150 MB on every release (DMG, tarball, AppImage). **Estimate:** Flatpak/OSTree deduplicates unchanged files between updates ([under the hood](https://docs.flatpak.org/en/latest/under-the-hood.html)), so it pays less on updates | Small |
| Choosing between presets (ticket 04) | Bundles one, or every preset | Fetches only the chosen one |
| Flatpak | No extra permission | Needs `--share=network`, which Flathub reviewers scrutinise ([permissions](https://docs.flatpak.org/en/latest/sandbox-permissions.html)) |
| Hosting | n/a | GitHub Releases: each file under 2 GiB, no bandwidth limit. [GitHub releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases). Pin a SHA-256 in the binary |
| macOS signing | The model sits inside the signed bundle. **Estimate:** a larger bundle means a slower first-launch Gatekeeper check | Outside the bundle, no signing impact |

## Packaging tools

- **cargo-packager** (CrabNebula): `.app`, `.dmg`, `.deb`, AppImage and pacman on Linux and macOS. Examples cover egui and Slint as well as Tauri. Its docs page doesn't mention signing or notarization. [cargo-packager docs](https://docs.crabnebula.dev/packager/)
- **cargo-bundle:** `.app`, `.deb`, AppImage. "Very early alpha … no guarantee of stability." It signs Apple bundles in-process with `apple-codesign`, but "It does not notarize artifacts." [cargo-bundle](https://github.com/burtonageo/cargo-bundle)
- **cargo-deb:** `.deb` only. Mature. [cargo-deb](https://github.com/kornelski/cargo-deb)
- **Hand-written scripts** (Zed's approach): `codesign`/`hdiutil`/`notarytool` on macOS and a tarball with a `.desktop` file on Linux. [bundle-mac](https://github.com/zed-industries/zed/blob/main/script/bundle-mac), [bundle-linux](https://github.com/zed-industries/zed/blob/main/script/bundle-linux)
- **rcodesign** covers signing and notarization in CI on any host. [apple-codesign](https://gregoryszorc.com/docs/apple-codesign/main/apple_codesign_getting_started.html)

## Recommendation (a recommendation, not a fact)

1. **macOS:** ship a `.app` in a DMG. Pay the 99 USD/year, then sign with Developer ID, enable the hardened runtime, notarize and staple, using `rcodesign` in CI. Without this, every user goes through Privacy & Security > Open Anyway, and the app can't be a Homebrew cask. If the fee is unacceptable, ship ad-hoc-signed builds with documented Open Anyway steps, and accept losing Homebrew and some trust.
2. **Linux:** two channels. (a) Flathub as the main launcher-integrated channel, with `--device=dri`, `--socket=wayland`, `--socket=fallback-x11` and `--filesystem=home:ro`. Measure portal-only folder access before choosing it over `home:ro`. (b) A Zed-style tarball with a `.desktop` file and an install script for people who avoid Flatpak. Use `cargo-deb` later if there is demand. Skip AppImage: no launcher entry by default, a FUSE 2 dependency, and a mount cost on every launch.
3. **Tooling:** use `cargo-packager` for `.app`/`.dmg`/`.deb`, with signing and notarization as separate `rcodesign` steps. Or copy Zed's plain scripts. Neither choice is hard to reverse.
4. **Model:** download on first run, after the user approves, into the data directory, verified against a pinned SHA-256 and hosted on GitHub Releases. Word search works before the model arrives. Installers stay small, users get only the preset they chose, and the bundle stays fast to verify. Revisit if ticket 04 picks a single model under about 30 MB. Bundling one that small is cheap.
5. **Paths:** resolve everything through XDG on Linux, `directories` or equivalent. On macOS, put index and model in `Application Support/<bundle-id>` with backup exclusion. Never write inside the bundle.
6. **Startup:** packaging is not the risk to the 200 ms target. Show the window before loading the index or model. Measure on second launch on macOS and with `flatpak run` on Linux.
