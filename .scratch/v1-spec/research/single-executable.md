# Single-executable Linux release

Research for ticket `issues/10-single-executable.md`. Checked 2026-11-26. It builds on [packaging.md](packaging.md) (no AppImage, XDG paths, Zed's tarball layout) and [embedding-presets.md](embedding-presets.md) (blink-8M embedded gives a 36.4 MB binary and loads in 46 to 50 ms; ORT adds about 40 MB). It doesn't repeat them.

Conventions: every fact has a link. **[measured here]** means a throwaway probe on this machine (i5-13500H, Arch, glibc 2.44, NVMe with Btrfs on dm-crypt, Rust 1.98.1). The probes are in the session scratchpad under `single-exe/probe` and `single-exe/ortprobe` and are not committed. **[estimate]** marks my judgment. The recommendation is in its own section at the end and is labeled as one.

## 1. glibc or static musl

### Static musl can't load GPU drivers

- With static linking, musl's `dlopen` is a stub that sets the error "Dynamic loading not supported" and returns null. [musl src/ldso/dlopen.c](https://git.musl-libc.org/cgit/musl/tree/src/ldso/dlopen.c)
- **[measured here]** A `+crt-static` `x86_64-unknown-linux-musl` probe got exactly that error for `libvulkan.so.1`, `libEGL.so.1`, `libwayland-client.so.0`, `libxkbcommon.so.0` and `libX11-xcb.so.1`. The same probe built for `x86_64-unknown-linux-gnu` opened all five.
- Both candidate toolkits load these libraries at run time:
  - **GPUI** now renders through wgpu with the `vulkan` and `gles` features on Linux. [gpui_wgpu/Cargo.toml](https://github.com/zed-industries/zed/blob/main/crates/gpui_wgpu/Cargo.toml). wgpu-hal loads Vulkan through `ash` plus `libloading`, and EGL through `khronos-egl` with `features = ["dynamic"]`. [wgpu-hal/Cargo.toml](https://github.com/gfx-rs/wgpu/blob/trunk/wgpu-hal/Cargo.toml). `gpui_linux` uses `wayland-backend` with `client_system` and `dlopen`, `x11rb`, and `xkbcommon` (x11 and wayland). [gpui_linux/Cargo.toml](https://github.com/zed-industries/zed/blob/main/crates/gpui_linux/Cargo.toml)
  - **Makepad** loads `libEGL.so.1` through its `ModuleLoader` [egl.rs](https://github.com/makepad/makepad/blob/main/platform/hal/src/backend/gl/egl.rs) and links `X11` and `Xcursor` at build time with `#[link(name = "X11")]` [x11/sys.rs](https://github.com/makepad/makepad/blob/main/platform/hal/src/backend/linux/x11/sys.rs).
- The Vulkan ICDs and Mesa drivers these loaders pull in are the system's own glibc-linked `.so` files, so they need a glibc process. **[estimate]** Even a dynamically linked musl binary would load a musl `ld.so` that can't host glibc-built drivers.
- Zed builds only its headless `remote_server` for musl. The editor itself is a glibc build. [bundle-linux](https://github.com/zed-industries/zed/blob/main/script/bundle-linux)

**Conclusion:** use a dynamically linked glibc executable. "Self-contained" then means no files of our own beside it. The system still supplies libc, libgcc_s and the graphics, display and keyboard libraries, the same set every Linux GPU app relies on.

### What the glibc floor should be

| Distro (supported in Nov 2026) | glibc | Source |
|---|---|---|
| Ubuntu 22.04 / 24.04 / 26.04 | 2.35 / 2.39 / 2.43 | [Launchpad glibc](https://launchpad.net/ubuntu/+source/glibc) |
| Debian 12 / 13 | 2.36 / 2.41 | [Repology glibc](https://repology.org/project/glibc/versions) |
| Fedora 43 / 44 | 2.42 / 2.43 | [Repology](https://repology.org/project/glibc/versions) |
| Arch, openSUSE Tumbleweed | 2.44 | [Repology](https://repology.org/project/glibc/versions) |
| RHEL/Alma 9 / CentOS Stream 10 | 2.34 / 2.39 | [Repology](https://repology.org/project/glibc/versions) |
| openSUSE Leap 15.6 | 2.38 | [Repology](https://repology.org/project/glibc/versions) |
| (Ubuntu 20.04, Debian 11) | 2.31 | [Launchpad](https://launchpad.net/ubuntu/+source/glibc), [Repology](https://repology.org/project/glibc/versions) |

- Rust's own floor for `x86_64-unknown-linux-gnu` is "kernel 3.2+, glibc 2.17+". [Rust platform support](https://doc.rust-lang.org/rustc/platform-support.html)
- **Building on a current distro raises the floor without telling you.** glibc 2.34 merged libpthread, libdl, libutil and libanl into libc. [LWN, glibc 2.34 release](https://lwn.net/Articles/864920/). **[measured here]** A trivial Rust probe built on Arch (glibc 2.44) needs `GLIBC_2.34` for `__libc_start_main` and `dlopen`. Arch's own Zed build needs `GLIBC_2.44`.
- Zed's official tarball states "glibc version >= 2.31 (Ubuntu 20 and newer)" on x86_64. [Zed Linux docs](https://zed.dev/docs/linux). WezTerm sidesteps the question by building one `.deb`/`.tar.xz`/AppImage per distro release (Ubuntu 16.04 through 26.04, Debian 9 through 12). [wezterm nightly assets](https://github.com/wezterm/wezterm/releases/tag/nightly). Alacritty's latest release (v0.17.0) has no Linux binary at all, only an `.msi`, `.exe`, `.dmg` and `Alacritty.desktop`/`.svg`. [alacritty v0.17.0](https://github.com/alacritty/alacritty/releases/tag/v0.17.0)
- There are two ways to pin the floor:
  - **Build in an old container**, such as `ubuntu:22.04` for 2.35.
  - **`cargo zigbuild --target x86_64-unknown-linux-gnu.2.35`.** Caveats: it "doesn't fully match" a real old sysroot, so 2.32 can be requested and still run on 2.31 where it should fail. Static glibc (`+crt-static`) is "not supported". [cargo-zigbuild](https://github.com/rust-cross/cargo-zigbuild)
  - Either way, CI should check the largest `GLIBC_` version in `readelf -V` against the floor.

### ONNX Runtime (balanced preset) raises the floor further

**[measured here]** A probe linking `ort` 2.0.0-rc.15 with its default prebuilt static ONNX Runtime came out as a 25 MB stripped binary. It needs:
- `libstdc++.so.6` (dynamic, up to `GLIBCXX_3.4.31`, i.e. GCC 13's libstdc++) in `NEEDED`;
- `GLIBC_2.38`, because pyke's prebuilt `libonnxruntime.a` itself references `__isoc23_strtol`/`strtoll`/`strtoul`/`strtoull`, which are 32 undefined references in the archive;
- `GLIBC_2.43` for libm functions such as `asinf` and `coshf`. These come from linking against this host's libm and would bind to older versions on an older sysroot **[estimate]**.

So with the default `ort` download, the balanced preset would not run on Ubuntu 22.04 (2.35), Debian 12 (2.36) or RHEL 9 (2.34). Three ways out:
- Build ORT from source in the floor container and link libstdc++ statically. `ort` supports pointing `ORT_LIB_PATH` at your own static build and prefers static linking. [ort linking](https://github.com/pykeio/ort/blob/main/docs/content/setup/linking.mdx)
- Use `load-dynamic`, which loads `libonnxruntime.so` "at runtime rather than linking at compile time" from a path set at run time. [ort linking](https://github.com/pykeio/ort/blob/main/docs/content/setup/linking.mdx). The library would then arrive with the balanced model as part of the one approved download, and the executable stays all Rust.
- Keep transformer presets out of v1.

## 2. Embedding the model: `include_bytes!` against a first-run download

- `include_bytes!` yields `&'static [u8; N]`. The docs promise nothing about alignment. [std::include_bytes](https://doc.rust-lang.org/std/macro.include_bytes.html)
- The data goes into a read-only `PT_LOAD` segment. **[measured here]** In the probe with 31 MB embedded, the first `R` segment is 0x1f157d4 bytes. The kernel maps ELF segments from the file instead of reading them in. [fs/binfmt_elf.c](https://github.com/torvalds/linux/blob/master/fs/binfmt_elf.c)
- `model2vec-rs` 0.5.1 has `from_borrowed(tokenizer, embeddings: &'static [f32], …)` and `from_borrowed_i8(…, &'static [i8], …)`, both documented as "zero-copy for embedded binary data". `from_bytes` instead parses into owned storage (`Storage::Owned`). [model2vec-rs model.rs](https://docs.rs/crate/model2vec-rs/0.5.1/source/src/model.rs). To use `from_borrowed`, the embedded f32 table must be 4-byte aligned. That needs a `#[repr(align(4))]` wrapper or a pre-aligned blob, because `include_bytes!` only guarantees `u8` alignment.

**Probe [measured here]**: 31 MB of random bytes (blink-8M's f32 table size) embedded in a release binary, against the same binary without them. Each process prints its RSS.

| Case | Result |
|---|---|
| Binary size | 0.37 MB without, 32.9 MB with |
| exec to exit, warm cache, embedded data untouched | p50 0.57 ms without, 0.53 ms with. RSS 2.3 MB both |
| Touch every page of the embedded data, warm cache | 1.1 to 1.9 ms, RSS rises to 34 MB (page-cache backed, shared, evictable) |
| Copy to the heap (`to_vec`), warm cache | 4.6 to 7.2 ms, RSS 66 MB (two copies) |
| Cold page cache (`posix_fadvise DONTNEED`, NVMe) | untouched: process 4.6 to 5.3 ms. Touch all: 5.2 to 5.5 ms. Heap copy: 8.2 to 10.6 ms |

What this means:
- An embedded model **doesn't slow the window down**. Untouched pages are never read. Even a cold read of all 31 MB is about 5 ms on NVMe. **[estimate]** A SATA SSD would take 15 to 60 ms and a spinning disk several hundred ms, which is one more reason to load the model off the UI thread.
- The 46 to 50 ms `from_bytes` load measured in embedding-presets.md is parsing and copying, not I/O. **[estimate]** With `from_borrowed` and a pre-converted table, the remaining cost is deserialising the 0.7 MB tokenizer, roughly 5 to 15 ms.
- Storing the int8 table pre-quantised shrinks an embedded blink-8M to about 8 MB of model data (estimate carried over from embedding-presets.md).
- Release size: GitHub release assets may be up to 2 GiB each. [GitHub releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases). A 40 to 70 MB binary **[estimate: toolkit plus tantivy plus embedded blink-8M, not measured with a UI]** is fine to host.
- First-run download (for the balanced and multilingual presets) stays as packaging.md recommends: the user approves it, it is pinned by SHA-256, and it goes to `$XDG_DATA_HOME/<app>/models`. Those files are read with `mmap`, not embedded.

## 3. Launcher entry and icon from the executable

### What the specs require

- Desktop files are looked up in `applications/` under `$XDG_DATA_DIRS`, with `$XDG_DATA_HOME` first. The desktop file ID is the path relative to that base. App names "should start with a reversed DNS domain name controlled by the author". [Desktop Entry spec: file naming](https://specifications.freedesktop.org/desktop-entry/latest/file-naming.html). `$XDG_DATA_HOME` defaults to `~/.local/share`, and `~/.local/bin` is the per-user binary directory that distributions "should ensure" is on `$PATH`. [XDG Base Directory spec](https://specifications.freedesktop.org/basedir/latest/)
- `Exec` may be a full path. Arguments with reserved characters (including spaces) must be quoted, and `"`, `` ` ``, `$` and `\` must be backslash-escaped inside quotes. [Exec key](https://specifications.freedesktop.org/desktop-entry/latest/exec-variables.html)
- `TryExec` is the "path to an executable file on disk used to determine if the program is actually installed". The entry may be ignored if it is missing. `Icon` is either an absolute path or an icon-theme name. `StartupWMClass` maps windows to the entry. [Recognized keys](https://specifications.freedesktop.org/desktop-entry/latest/recognized-keys.html)
- On Wayland, `xdg_toplevel.set_app_id` should "match the basename of the application's .desktop file". [xdg-shell](https://wayland.app/protocols/xdg-shell). On X11, set `StartupWMClass` to the WM class.
- Icons: install into `hicolor`. "Minimally you should install a 48x48 icon", with an optional SVG in `scalable/apps`. PNG, XPM or SVG only. Icon caches check the mtime of the top-level theme directory, so touching `…/icons/hicolor` after writing an icon is enough. The user base is `$XDG_DATA_DIRS/icons` (plus legacy `~/.icons`). [Icon Theme spec](https://specifications.freedesktop.org/icon-theme/latest/)
- `update-desktop-database` only builds "a cache database of the MIME types handled by desktop files". [man page](https://man.archlinux.org/man/update-desktop-database.1). It isn't needed unless we register MIME types, which a search app does not.

### How Zed does it

Zed's install script extracts the tarball to `~/.local/zed.app` and symlinks `~/.local/bin/zed`. It then copies `dev.zed.Zed.desktop` to the user's applications directory and uses `sed` to rewrite `Exec=` and `Icon=` to absolute paths under `~/.local/zed.app`. It runs no `update-desktop-database` and no icon-cache refresh. [install.sh](https://github.com/zed-industries/zed/blob/main/script/install.sh). `zed --uninstall` removes the install the symlink points to. [Zed Linux docs](https://zed.dev/docs/linux). The distro `.desktop` file uses `TryExec=zeditor` and `Icon=zed` (on this machine, `/usr/share/applications/dev.zed.Zed.desktop`).

### What that means for us: the executable is its own installer

The design below is a proposal **[estimate]**.

1. **First launch, from wherever the file is (usually `~/Downloads`).** Show the window, then offer one choice: "Add to app launcher". Do nothing silently. This writes outside the app's data folder, and the user should see that it happens.
2. **Install.** Copy (not move) the running executable to `~/.local/bin/<app>`. Use a temp file plus `rename(2)` so a half-copied binary is never visible. `rename` replaces the target atomically but fails with `EXDEV` across mounts. [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html). Then:
   - write `~/.local/share/applications/<rdns-id>.desktop` with `Exec="<abs path>"`, `TryExec=<abs path>`, `Icon=<rdns-id>`, `StartupWMClass=<rdns-id>`, `Categories=Utility;` and `Keywords=`;
   - write the icon from `include_bytes!` to `~/.local/share/icons/hicolor/{48x48,128x128,256x256}/apps/<rdns-id>.png` and `scalable/apps/<rdns-id>.svg`, then touch the `hicolor` directory;
   - set the Wayland `app_id` to the same `<rdns-id>`.
   Resolve paths through `$XDG_DATA_HOME`, falling back to `~/.local/share`.
3. **Make it idempotent.** On each launch, check whether the `.desktop` file exists and its `Exec` names an existing file. If the user deleted the installed copy, `TryExec` hides the stale entry. Re-offer the install only if the user hasn't declined it. Record that choice in `$XDG_CONFIG_HOME/<app>`.
4. **Uninstall:** a `--uninstall` flag and a button in Settings. It removes the `.desktop` file, the icons and `~/.local/bin/<app>`. On Linux a running binary can be unlinked, and `self_delete` "immediately" removes the directory entry on Unix. [self-replace 1.5.1](https://docs.rs/self-replace/latest/self_replace/). Data, index and models in `$XDG_DATA_HOME`/`$XDG_CACHE_HOME`/`$XDG_CONFIG_HOME` go only if the user ticks "also delete index and models". Then print or show exactly which paths were removed.
5. **Execute bit [estimate]:** a file downloaded in a browser usually arrives without `+x`, so the download page needs a `chmod +x` line. Alternatively, offer an optional one-line `curl … | sh` that only downloads the file, makes it executable and runs `<app> --install`, the same flow as step 2.

## 4. Update notification without a background process

- `GET /repos/{owner}/{repo}/releases/latest` returns "the most recent non-prerelease, non-draft release". [GitHub REST: releases](https://docs.github.com/en/rest/releases/releases#get-the-latest-release). Unauthenticated REST calls are limited to "60 requests per hour" per IP. [REST rate limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)
- `https://github.com/<owner>/<repo>/releases/latest/download/<asset>` always serves the named asset of the latest release. [Linking to releases](https://docs.github.com/en/repositories/releasing-projects-on-github/linking-to-releases). A small `latest.json` asset holding the version, SHA-256 and release-notes URL can therefore be read without the API rate limit.
- `self-replace` (1.5.1) places the new file "right next to the current executable" and swaps it in with an atomic `rename`. [self-replace](https://docs.rs/self-replace/latest/self_replace/). Replacing a running binary on Linux is safe because the running process keeps the old inode. That's the standard Unix behaviour the crate relies on.

**Design [estimate]**, within the rule "no network except an approved model download":
- **Off by default.** During first run, and in Settings, ask "Check for new versions when the app starts?" with the exact URL shown.
- **If enabled:** one HTTPS GET of `latest.json`, at most once per 24 h, on a background thread after the window is up and never blocking startup. Store the last check time in `$XDG_STATE_HOME`. Show a quiet "Version X is available" line with a link to the release page. No telemetry and no identifiers beyond what an HTTP GET carries.
- **Optional in-app update:** download the new executable, check its SHA-256 from `latest.json` (and ideally a signature against a public key compiled into the binary), then `self_replace` it. The change takes effect on the next launch. Do this only if the running binary is the installed copy in `~/.local/bin` and is writable. Otherwise only link to the release page. A copy installed by a distro package should never update itself.
- **Without opting in:** Settings shows the current version and a "Check now" button that does the same single GET on demand.

## Recommendation (a recommendation, not a fact)

1. **Target:** `x86_64-unknown-linux-gnu`, dynamically linked against glibc, with no files of our own beside the executable. Not musl: static musl can't `dlopen` Vulkan, EGL or Wayland (verified).
2. **Floor: glibc 2.35**, which covers Ubuntu 22.04+, Debian 12+, Fedora, Arch, Tumbleweed, Mint 21+ and RHEL/Alma 10. Build in an `ubuntu:22.04` container (or `cargo zigbuild --target x86_64-unknown-linux-gnu.2.35`). Fail CI if `readelf -V` shows anything above `GLIBC_2.35`, and smoke-test `--version` in `ubuntu:22.04`, `debian:12`, `fedora` and `archlinux` containers. Drop to 2.34 only if RHEL 9 users matter.
3. **Fast preset:** embed blink-8M as a pre-converted, aligned int8 (or f32) table and load it with `from_borrowed`. The cost is about 8 to 31 MB of file size and nothing at exec (measured). Load it on a background thread after the first frame.
4. **Balanced and multilingual presets:** first-run download as before. If they use ORT, ship it via `load-dynamic` inside the same approved download, rather than statically linking pyke's prebuilt library. That library needs glibc 2.38 and a GCC 13 libstdc++ (measured), which breaks the floor. Building ORT from source in the floor container is the alternative if one file must hold everything.
5. **Launcher:** the executable installs itself when asked: copy to `~/.local/bin`, a reverse-DNS `.desktop` file with absolute `Exec`/`TryExec`, hicolor icons at 48 px or larger plus SVG, and an app_id matching the file name. `--uninstall` and a Settings button reverse it. Index and model data are deleted only on explicit request.
6. **Updates:** an opt-in check of a `latest.json` release asset, at most daily and after the window is up. Show a notice. In-app replacement via `self-replace` only for the `~/.local/bin` copy and only after hash (and preferably signature) verification.
7. **Still unmeasured:** the stripped size and cold-start time of a real GPUI or Makepad window in a binary built on the floor container. The toolkit prototype should report both.
