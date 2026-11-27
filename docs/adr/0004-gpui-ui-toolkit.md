# The UI is GPUI, pinned to one snapshot

The app's UI uses GPUI (the `gpui-pre` 0.3.14 snapshot) with `gpui-base` and `gpui-component` 0.11 for the text input and virtualized list. It is the only Rust toolkit we tried that is MIT/Apache-compatible, keeps C and C++ out of the default path, and exposed a working screen-reader tree on Linux in a prototype.

GPUI is pre-1.0 and breaks often, so Cargo.toml pins the exact version and upgrades are a deliberate task. Accessibility is opt-in per element: every list row and custom control we draw needs a role and a label. The 200 ms launch target is at risk (132 to 159 ms warm, 883 ms cold, with an empty view) and has to be re-measured in the real app.

## Considered Options

- Makepad: faster launch and a smaller binary, but its accessibility never registered on this system, its crates.io release is stale, and it opens all input devices at launch. Typing was not tested.
- Slint: GPLv3 or a proprietary royalty-free licence, so no permissive option for a public MIT/Apache app.
- Iced: no screen-reader support. Freya: renders with Skia (C++). egui: open IME bugs and a basic layout engine. Xilem: right design, alpha maturity.
- GTK4 or Qt: best accessibility and input methods, but a C or C++ UI stack. The fallback if GPUI fails the launch or accessibility checks.
