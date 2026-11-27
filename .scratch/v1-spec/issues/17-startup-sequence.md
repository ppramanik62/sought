# Startup sequence

Type: prototype
Status: resolved
Blocked by: 02, 07, 13

## Question

What appears in which order between launch and a usable window, and can it meet the 200 ms target? Launch reopens the last note with an empty, focused search box (13), and the index segments are memory-mapped (07).

To decide by building and measuring it in GPUI:

1. **First frame.** What's drawn first: the window with the last note, the tree, the search box? Measure against the 200 ms target; the GPUI prototype's cold start was 883 ms (02).
2. **Word results before meaning.** Typing works the moment the box is focused. Word results come from the word index; meaning results join once blink-8M is loaded. How long does loading take, and does anything show that meaning results are pending?
3. **Launch rescan.** The content-hash rescan and inotify (07) run after the first frame. What, if anything, shows while they run, and what happens when they find the open note changed or gone?
4. **Fonts and theme.** No flash of the wrong theme or a fallback font on launch.

Output: measured timings, the order of work, and any change to the 200 ms target.

## Answer

Resolved by prototype on 2026-11-27 (deleted after the decision). It's a GPUI window with ticket 13's layout over synthetic vaults of 20k and 100k notes (the evaluation vaults copied into folders), a stand-in index (tree, fst word index, int8 vectors), blink-8M compiled in, and the launch rescan plus inotify. Times are ms from exec to the mark, medians of 3 to 5 launches. Machine: Intel Iris Xe (Mesa) with an NVIDIA dGPU, Hyprland, btrfs on NVMe, release build.

| Launch | First render | First frame drawn | Window mapped | Meaning ready | Rescan + inotify done |
|---|---|---|---|---|---|
| 20k, warm | 139 | 172 | **193** | 181 | 244 |
| 100k, warm | 152 | 184 | **209** | 193 | 511 |
| 20k, cold page cache | 166 | 199 | **214** | 208 | 274 |
| 100k, cold page cache | 179 | 210 | **241** | 220 | 544 |
| 20k, empty shader cache (first launch, or first after a Mesa update) | 256 | 285 | **305** | 295 | 370 |
| 20k, warm, NVIDIA Vulkan driver hidden | 93 | 128 | **143** | 137 | 213 |

**Where the time goes (20k, warm).** Exec to `main` takes 3 ms (17 ms cold, for an 89 MB binary). In `main`: the theme 1.5 ms, the tree 2 ms at 20k and 15 ms at 100k, the note names 1 to 5 ms, the last note read and parsed under 1 ms, and the word index mapped in under 1 ms. GPUI's platform start takes about 12 ms, including a scan of every system font. Inter and gpui-component take 2 ms. Then `open_window` takes about **115 ms before the first render**. That is wgpu enumerating and testing every Vulkan and GL adapter, and on this hybrid laptop about 55 ms of it is probing the NVIDIA driver. Layout and paint of the first frame take about 30 ms. The ticket 02 cold start of 883 ms was an empty shader cache on top of a cold disk.

1. **First frame.** Everything in it is read on the main thread before the window opens, so it lands complete: the window with the tree scrolled to the open note, the focused empty search box, and the last note in the reader. The note is read from disk, not from the index. Nothing in the window is drawn progressively, and no splash or skeleton screen is needed. The 200 ms target holds warm at 20k (193) and slips past it at 100k (209) and cold (214 to 241). The GPU adapter probe is GPUI's, not ours, and it is the one large cost we could cut.
2. **Word results before meaning.** blink-8M (embedded) is parsed on a thread started first thing in `main`, taking 30 to 45 ms, and is ready on the UI thread about 10 ms after the first frame in every case. That's before anyone could type. So nothing shows that meaning is pending. If a query does exist when the model arrives, results don't re-run: per ticket 14, they re-run only on a keystroke, and the next keystroke brings in meaning. At 100k a keystroke took 10 to 11 ms (word lookup + flat int8 scan + RRF), inside a frame but tight. That's for the build, not this ticket.
3. **Launch rescan.** It starts after the first frame, off the UI thread, and shows nothing while it runs: 20k takes 70 ms, 100k takes 320 ms, plus 120 ms to set up inotify at 100k. 2,000 notes with a new mtime but the same content cost about 60 ms more to hash. It only updates the index and the tree. **The open note changed:** it is already current in the first frame, because launch reads it from disk, so the reader does nothing. After launch, inotify reloads it in place and keeps the scroll position. **The open note gone:** launch already knows, because the read fails, so the reader's first frame shows the note's title and one sentence: "This note was moved or deleted. Pick another from the tree." (The prototype showed it 70 ms late, after the rescan. Don't copy that.) The rescan then drops the row from the tree.
4. **Fonts and theme.** Inter is added from embedded bytes before the window opens, so no fallback font ever shows. Looking up the system `monospace` family for code blocks costs nothing measurable. **Theme:** on Wayland, GPUI learns the system theme from the settings portal only after its event loop runs. It first reports its default (light) and then the real value about 15 ms later. Applying those events directly (`PROTO_TRUST_GPUI=1`) draws the first frame light on a dark desktop, and so does trusting GPUI's initial appearance. Decided: read `org.freedesktop.appearance color-scheme` from the portal synchronously in `main` (1.5 ms, light if there's no portal). Treat GPUI's appearance events only as a hint, re-read the portal off the UI thread, and apply its answer. A theme cached from the last launch costs nothing but is wrong after the system theme changes while Sought is closed.

**Order of work:**

1. `main`: start the blink-8M load thread, read the theme from the portal, then read the manifest, the tree, the last note from disk and parse it, and map the word index.
2. GPUI start, add Inter, gpui-component and theme tokens.
3. Open the window: GPU adapter, then the first render with everything above, then the first frame.
4. After the first frame: join blink-8M and map the vectors; run the launch rescan and then start inotify.

**Target.** Keep 200 ms, defined as window mapped after a warm launch at 20k notes on the reference machine. Add 250 ms for a cold page cache at 100k, and exempt the first launch after a GPU driver update (shader compile). Hitting it with room to spare needs the adapter probe cut. Two ways, decided when building: (a) patch the pinned GPUI to try the compositor's GPU (it already computes `CompositorGpuHint`) before enumerating the rest; or (b) remember the driver that worked last launch and restrict the Vulkan loader to it with `VK_LOADER_DRIVERS_SELECT`, retrying without the filter if the window fails to open. Either way this measured 128 ms to the first frame and 143 ms to mapped.
