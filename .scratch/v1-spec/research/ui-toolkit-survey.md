# UI toolkit survey (2026-11-26)

Desk research for ticket 02. Makepad was tested at commit `506ec05` (2026-10-31). Data from crates.io and GitHub on 2026-11-26. Nothing here is measured on our workload yet; the prototypes do that.

Requirements pulled from the map: all Rust (ADR 0001: no C/C++ on the default path), MIT or Apache-2.0 app, Linux only, original look, window visible under 200 ms, one-frame updates per keystroke, typeset text with inline marks, a thousand-row scrolling list, a text field, custom drawing for the map of meaning, screen-reader support.

| Toolkit | Version (crates.io) | Licence | Linux screen reader | Verdict |
|---|---|---|---|---|
| GPUI | gpui 0.2.2 (2026-10-30), 336k recent downloads | Apache-2.0 | AccessKit in the crate (`src/window/a11y.rs`) | Prototype |
| gpui-component | 0.11.0 (2026-11-23), 699k recent downloads | Apache-2.0 | not verified | Prototype with GPUI: Input, List, VirtualList, Table |
| Makepad | crates.io 1.0.0 is stale (2025-05); `main` is a rewrite (`platform/hal`, new `libs/a11y`), last push 2026-10-31 | MIT | `linux_atspi` test rig in `tools/a11y_rigs` | Prototype from git; unstable API |
| egui | 0.37.0 (2026-10-15), 11M recent downloads | MIT/Apache-2.0 | AccessKit | Control, not a finalist: open IME bugs (#8813, #3532), basic layout, immediate-mode look |
| Xilem / Masonry | 0.4.0 (2025-10-29), 4.6k recent downloads | Apache-2.0 | AccessKit, first-class | Watch: Vello and Parley are right for the map and marked text, but alpha and tiny usage |
| Slint | 1.19.1 | GPLv3, royalty-free (proprietary), or commercial | AccessKit via winit | Out: no permissive option for a public MIT/Apache app |
| Iced | 0.14.0 (2025-12-07) | MIT | none upstream (issues #552, #282 open) | Out: no screen reader |
| Freya | 0.5.4 | MIT | AccessKit | Out: renders with Skia (C++), breaks ADR 0001 |
| Dioxus (webview) / Tauri | 0.7.10 | Apache-2.0 | browser's | Out: not a Rust UI, webview dependency |
| Dioxus Native (Blitz) | 0.7.10 | Apache-2.0 | partial | Out for v1: HTML/CSS engine still beta |
| Floem | 0.2.0 (2024-11), repo still active | MIT | none found | Out: stale release, no a11y |
| Vizia | 0.4.0 | MIT | none found | Out: small, no a11y |
| GTK4-rs, Qt (cxx-qt) | n/a | LGPL | native, best | Out: C/C++ UI stack; keep as the fallback if screen-reader or IME quality blocks every Rust toolkit |

## Correction made while researching

A first guess said Makepad had no accessibility. The repo says otherwise: `main` has a `libs/a11y` crate, backends for Linux, Windows, Apple and Android, and a `linux_atspi` rig. How complete the Linux path is stays open until the prototype is run under Orca.

## Open questions for the prototypes

- GPUI: does `Input` from gpui-component expose its text to AT-SPI? Does inline styled text (marks) work inside a virtualized list row? Startup to first frame on Wayland with Mesa Vulkan.
- Makepad: building from git, is the API stable enough to write against? Inline marks in a long list? Text input quality, IME.
- Both: custom drawing for the map (thousands of points, hit testing), frame time while typing, release binary size.

## Test machine

Intel Iris Xe (Mesa), Wayland, 16 threads, 15 GB RAM, rustc 1.98.1.
