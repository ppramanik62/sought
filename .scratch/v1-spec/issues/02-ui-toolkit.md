# UI toolkit: GPUI or Makepad

Type: prototype
Status: resolved

## Question

Which Rust UI toolkit does the app use? Build the same small window in GPUI and in Makepad: a text field and a scrolling list of a few thousand passages with typeset text and inline marks. Compare text rendering quality, startup time to first frame, frame time while typing, screen-reader support on Linux, how hard custom drawing is (needed later for the map of meaning),. Report binary size and cold-start time to first frame.

## Answer

**GPUI**, on the `gpui-pre` 0.3.14 snapshot with `gpui-base` / `gpui-component` 0.11 for the text input and virtualized list. The ticket named two candidates; the survey widened it to twelve and cut ten (see [ui-toolkit-survey.md](../research/ui-toolkit-survey.md)). Prototypes for both finalists live in `prototypes/ui-toolkit/` (same 5,000 generated passages, a text field, a virtualized list, inline marks).

Measured on this machine (Intel Iris Xe, Mesa, Wayland, release builds, warm file cache):

| | GPUI | Makepad (`main`, 2026-10-31) |
|---|---|---|
| Launch to first render of our view | 132 to 159 ms (883 ms on the very first, cold run) | 55 to 74 ms |
| Keystroke to view rebuilt (5,000 passages, naive filter) | 0.9 to 1.5 ms, about 0.9 ms of it my filter | not measured: synthetic keystrokes and clicks never reached the window |
| Binary, release / stripped | 57 MB / 42 MB | 35 MB / 27 MB |
| Clean build | 3 min 26 s | 1 min 20 s |
| Text and marks | sharp; `StyledText` highlights inside list rows, no extra work | sharp; marks only through the `Html` widget (`<b>`), no background highlight, row text overflowed my fixed 76 px |
| Screen reader on Linux | works through AccessKit and AT-SPI: the entry is exposed alone; list rows appear only after we give each a role and label, and only visible rows are in the tree | never registered on this machine: it waits for a `ScreenReaderEnabled` property that this system's AT-SPI bus does not have |
| Custom drawing (map of meaning) | `painting.rs` example (paths, canvas); not built | shader and draw primitives; not built |

What decided it:

- GPUI's accessibility works end to end here and Makepad's did not; screen-reader support was the one requirement a toolkit cannot be talked into later.
- GPUI's launch is over half of the 200 ms budget with an empty view. Cold start is the risk to watch; the first run was 883 ms.
- Makepad is faster to start and smaller, but its crates.io release is stale (May 2025, v1.0.0), `main` is a rewrite, the API is script-based and shifting, and every launch tried to open all `/dev/input` devices for gamepad support, which an app that reads people's notes should not do.

Not settled by the prototype:

- Real-keyboard latency in Makepad (could not drive it), and Orca speaking output (read the AT-SPI tree only, did not run Orca).
- Whether the 132 ms launch shrinks with a real view and a pre-warmed shader cache, or grows.
- GPUI is pre-1.0: we pin the exact `gpui-pre` version and take upgrades deliberately. The app depends on `gpui-base` behaviour and our own styling, not on `gpui-component`'s look (Original UI: nothing copied from a named app).
- Fallback if GPUI fails the launch or accessibility checks in the real app: Xilem/Masonry, then GTK4-rs or Qt.
