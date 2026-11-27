# Startup sequence

Type: prototype
Status: open
Blocked by: 02, 07, 13

## Question

What appears in which order between launch and a usable window, and can it meet the 200 ms target? Launch reopens the last note with an empty, focused search box (13), and the index segments are memory-mapped (07).

To decide by building and measuring it in GPUI:

1. **First frame.** What's drawn first: the window with the last note, the tree, the search box? Measure against the 200 ms target; the GPUI prototype's cold start was 883 ms (02).
2. **Word results before meaning.** Typing works the moment the box is focused. Word results come from the word index; meaning results join once blink-8M is loaded. How long does loading take, and does anything show that meaning results are pending?
3. **Launch rescan.** The content-hash rescan and inotify (07) run after the first frame. What, if anything, shows while they run, and what happens when they find the open note changed or gone?
4. **Fonts and theme.** No flash of the wrong theme or a fallback font on launch.

Output: measured timings, the order of work, and any change to the 200 ms target.
