# Single-executable Linux release

Type: research
Status: resolved
Blocked by: 04

## Question

How does v1 ship as one executable file that runs on most Linux desktops? Find which glibc baseline (or static linking) to build against so it runs on current Ubuntu, Fedora and Arch while still loading the system's Vulkan or OpenGL drivers; whether the chosen embedding model can be embedded in the binary and what that does to file size and startup time; how the executable adds its own launcher entry and icon (for example writing a `.desktop` file on first run); and how it updates itself or tells the user a new version exists without a background process.

## Answer

- Ship a dynamically linked `x86_64-unknown-linux-gnu` binary with nothing of ours beside it. Static musl is out: its `dlopen` is a stub, and a probe failed to load Vulkan, EGL, Wayland and xkbcommon. GPUI (wgpu) and Makepad both load those libraries at run time.
- Recommendation: glibc floor 2.35, covering Ubuntu 22.04+, Debian 12+, Fedora, Arch and RHEL 10. Build in an `ubuntu:22.04` container or with `cargo zigbuild --target x86_64-unknown-linux-gnu.2.35`, and have CI check `readelf -V`. Building on a current distro silently needs at least glibc 2.34.
- Embedding blink-8M is free at startup. Embedded data is mapped from the file and paged in only when touched: exec took 0.53 ms against 0.57 ms without, and a cold read of all 31 MB took about 5 ms on NVMe. Load it with model2vec-rs `from_borrowed` (zero-copy, needs 4-byte alignment) off the UI thread.
- Pyke's prebuilt static ONNX Runtime needs glibc 2.38 and a GCC 13 libstdc++ (measured), which breaks the floor. Ship ORT via `load-dynamic` inside the balanced preset's approved download, or build it in the floor container.
- Launcher: on request, the executable copies itself to `~/.local/bin` and writes a reverse-DNS `.desktop` file (absolute `Exec`/`TryExec`) and hicolor icons. It sets the Wayland app_id to match. `--uninstall` and a Settings button reverse it. No `update-desktop-database` is needed.
- Updates: an opt-in, at most daily, post-window GET of a `latest.json` release asset (no API rate limit), which shows a notice. Optional `self-replace` after hash verification, only for the `~/.local/bin` copy.

Findings: [research/single-executable.md](../research/single-executable.md)

## Amendment (2026-11-26, later)

The user dropped the single-executable requirement: v1 just needs to be a normal Linux app. The findings stay as reference (glibc floor, launcher entry, update check), but nothing here binds the spec. Libraries such as ONNX Runtime may ship alongside the binary.
