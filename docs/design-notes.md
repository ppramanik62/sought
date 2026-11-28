# Design notes

Decisions that cross module or crate boundaries and have no single place in the code to live. Code points here with `// See "<section>" in docs/design-notes.md.` Each section says what was decided and why. Single-module decisions belong in that module's comments instead, and decisions big enough to need alternatives weighed belong in `docs/adr/`.

## Workspace layout

Three crates in one workspace:

- `crates/engine` (`sought-engine`) indexes and searches. It has no UI, no D-Bus and no GPUI, so tests, the evaluation gate and the app all drive it the same way.
- `crates/app` (`sought`) is the binary: GPUI views over a headless app state, desktop integration and the command line.
- `xtask` holds repo tooling (CI checks, the glibc floor, the licence list, and later the evaluation gate and the benchmarks). Tooling is Rust, not shell (design standards, "Tooling"). It isn't in `default-members`, so a plain `cargo build` builds only what ships.

Lints are configured once, in the workspace `[lints]` table, and every crate opts in with `[lints] workspace = true`. Function length (70 lines) and the ban on `debug_assert!` and `catch_unwind` are in `clippy.toml`. Line length (100 columns) is in `rustfmt.toml`. Every crate root has `#![forbid(unsafe_code)]`.

## Release profile

`panic = "abort"` makes a failed assertion end the process, so corrupt state is never carried forward, and `catch_unwind` is banned for the same reason. `overflow-checks = true` keeps integer overflow a crash in the build users run, not a silent wrap. `debug-assertions = false` is stated so that nobody mistakes `debug_assert!` for a release check; it's banned anyway.

## GPUI pin

GPUI is pre-1.0 and breaks often (ADR 0004). The workspace pins `gpui-pre` and `gpui-pre-platform` at `=0.3.14`, and `gpui-base` and `gpui-component` at `=0.11.0`. `gpui-base` is pinned directly even though only `gpui-component` uses it today, so this repo's manifest holds its version. An upgrade is a deliberate task: bump all four together, re-run the launch-time and accessibility checks from ticket 02, and commit the lockfile.

`gpui-pre-platform` is built with only its `wayland` and `x11` features. The defaults add a web-only feature, and `font-kit` and `runtime_shaders` only matter on macOS.

## glibc floor

The release binary has to run on Ubuntu 22.04 (glibc 2.35) and newer. A binary only needs the glibc symbol versions it was linked against, so CI builds inside `ubuntu:22.04` and `cargo xtask glibc-floor` reads the binary's version needs with `readelf -V` and fails above 2.35. The check is meaningless on a newer distro, which is why `cargo xtask ci` leaves it out and the workflow runs it after the container's release build.

## Build dependencies

The binary links `libxcb`, `libxkbcommon` and `libxkbcommon-x11` besides glibc. Building it on Ubuntu 22.04 needs `pkg-config`, a C toolchain, `libxcb1-dev`, `libxkbcommon-dev`, `libxkbcommon-x11-dev`, `libwayland-dev`, `libfontconfig-dev` and `libfreetype-dev`. The list lives in both jobs of `.github/workflows/ci.yml`; keep all three in step.

## Licences

Sought is `MIT OR Apache-2.0`, with `LICENSE-MIT` and `LICENSE-APACHE` at the root. The release tarball (ticket 44) ships both files, where the spec says `LICENSE`.

`THIRD-PARTY-LICENSES.md` lists every crate linked into the binary for x86_64 Linux, with each distinct licence text once. `cargo xtask licences` writes it from `cargo metadata`, and `cargo xtask ci` fails when it's out of date, so a dependency change can't ship without its licence. Build and dev dependencies and proc-macros are left out because they aren't in the binary.

`cargo deny` allows only permissive licences, plus one MPL-2.0 exception for `option-ext`, which GPUI's font loader pulls in through `dirs`. MPL is file-level copyleft, and we ship that crate unmodified with its text, which MPL allows.
