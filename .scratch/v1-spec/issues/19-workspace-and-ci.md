# 19: Workspace and CI

**What to build:** A Rust workspace with three parts (engine library, app binary, xtask) that builds and opens an empty Sought window, with every standard that can be enforced by tooling switched on from the first commit. Human: the user picks the licence (MIT or Apache-2.0, or both).

**Blocked by:** None (can start immediately)

**Status:** ready-for-human

Spec: [spec.md](../spec.md)

- [ ] Toolchain pinned; `edition` and `rust-version` set
- [ ] Release profile has `panic = "abort"` and `overflow-checks = true`
- [ ] Lints in the workspace `[lints]` table: `clippy::pedantic`, `unwrap_used`, `as_conversions`, `arithmetic_side_effects`, `undocumented_unsafe_blocks`, `large_types_passed_by_value`; `#![forbid(unsafe_code)]` in every crate
- [ ] GPUI pinned exactly to `gpui-pre` 0.3.14 with `gpui-base` and `gpui-component` 0.11 (ADR 0004)
- [ ] `sought` opens an empty window with app ID `io.github.ppramanik62.Sought`
- [ ] CI runs fmt, clippy with warnings denied, tests, `cargo deny`, and a `readelf -V` check that the binary needs glibc 2.35 or older, built in an `ubuntu:22.04` container
- [ ] `Cargo.lock` committed; licence file and third-party licence list in place
- [ ] A design-notes file exists for cross-module decisions
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
