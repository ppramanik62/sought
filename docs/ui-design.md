# Design rules

Read this before touching any UI: the app, a prototype or a mockup. It follows Emil Kowalski's design engineering approach: taste is trained, unseen details compound, and good defaults matter more than options. Every rule carries its reason. If a rule blocks something the product needs, change it here first, with the reason, instead of working around it.

## What the app should feel like

Very clean, fast and quiet. The notes are the content; the interface is the calmest thing on screen. Someone who uses it all day should never wait for it, never lose their place, and never notice a decision that was made for them, because it was the right one. Light and dark are equally finished; the app follows the system theme unless the user picks one.

## UX principles for this app

These come before any visual rule.

1. **The list never moves under the user.** Results update on every keystroke and meaning results join about 300 ms later. Nothing may push the result list down while someone is typing: the answer card fades in where it won't shift what's already visible, or holds its place. A selected result stays selected while it's still in the list.
2. **Keyboard first.** Every action has a key, and typing works without clicking into the search box. Arrows move the selection, Enter opens, Esc goes back one step and never further.
3. **Instant for what's frequent.** Typing, selecting, opening and going back happen hundreds of times a day, so they get no animation at all. See the motion table below.
4. **Never lose the reader's place.** Going back returns to the same query, the same selection and the same scroll position.
5. **Show why it matched, quietly.** Match marks are the product's core signal, so they're the clearest marks in the content, but they're monochrome like everything else. They must still read as calm text, not as a highlighter.
6. **Empty states and errors say what to do next**, in one sentence. Nothing apologises.
7. **Good defaults over options.** Settings exist where people expect a choice (theme, open-in app, motion, and the embedding preset once there is more than one), but the default has to be right for someone who never opens Settings.

## Colour

Monochrome: a 12-step neutral scale (the Radix model) and nothing else. No hue anywhere, not even for focus or matches. Every colour is referenced by token; raw values live only in the theme file.

| Step | Use |
|---|---|
| `gray-1` | window background |
| `gray-2` | the left pane's surface |
| `raised` | raised surfaces: fields, buttons, keys, the answer card, the current passage, images, the palette, menus, toasts (white in light; one step lighter than `gray-2` in dark) |
| `gray-a3` | selected row; `gray-a2` for pointer hover |
| `gray-10` | placeholder and tertiary text |
| `gray-11` | secondary text: paths, counts, excerpts |
| `gray-12` | primary text |
| `gray-12` (as a line) | focus ring; word-match underline; words side of the match meter |
| `gray-a4` | wash behind the closest-in-meaning sentence |
| `gray-a5` | meaning side of the match meter |

- The two match signals are told apart by form, not hue. **Words** are underlined: solid and dark for an exact word, light for another form of the word, dotted for a close spelling. **Meaning** is a neutral wash behind the closest sentence. In the note finder, matched letters are weight 500.
- Alpha steps (`gray-a*`) are used for overlays so they work on any surface. The solid steps are fixed values: no `color-mix`, no computed tints.

## Type

- One family: Inter (variable, bundled), with `cv11` and `ss01` on. Fallback `system-ui`. The one exception is code blocks and inline code, which use the system monospace font (fontconfig `monospace`) because code needs fixed-width columns.
- One scale, in px: 12, 13, 14, 16, 20, 24. Reading text is 16 with line height 1.65 and a measure of about 66 characters. Navigation (the left pane, the reader margin, menus) is 13, so it sits a step quieter than the note. Body text elsewhere (Settings, dialogs) is 14.
- Two weights: 400 and 500.
- Titles at 20 and above get `-0.01em` tracking. Nothing is ever uppercase.
- Numbers that change (counts) use tabular figures.

## Shape and depth

- Radii: 6 for small controls and marks, 8 for rows and buttons, 12 for cards and floating panels.
- No borders, hairline rings or divider lines anywhere. Depth comes from a surface plus a soft shadow, in three steps:
  - `shadow-1` for controls: fields, buttons, keys, images.
  - `shadow-2` for raised content (the answer card, the current passage) and for a control's hover or focus.
  - `float-shadow` for things above the window: the palette, menus, toasts.
- Panes separate by surface colour and a soft edge shadow (`shadow-edge`), not a line. A bar casts `shadow-bar` only while content is scrolled beneath it.
- Groups inside a surface separate by spacing or a faint fill (`gray-a2`), never a rule.
- Rows never get shadows; selection stays a neutral fill.
- In dark mode shadows read weakly, so raised surfaces are lighter and carry a 1 px inner top highlight. That highlight is part of the shadow, not a border.
- Spacing on a 4 px grid.
- The left pane is 320 px. Its top row is 52 px, level with the reader's bar, so the window has one top edge. Fields in it are 32 px tall and rows 28 px. The mode toggle is two plain 24 px text tabs, sized to their labels; the chosen one gets the selection fill, with no track and no shadow.
- Everything in one column shares the same left and right edges: the search field, the answer card, result rows and their selection fill. No negative margins to make a fill stick out. Content sits 16 px inside each container, so text lines up from top to bottom.

## Motion

Before animating anything, answer in order: should it animate at all, what is it for, which easing, how long.

| What | How often | Motion |
|---|---|---|
| Typing, result list updates | constantly | none |
| Moving the selection | constantly | none |
| Opening a result or going back, by keyboard | hundreds a day | none |
| Opening a result by pointer | tens a day | content opacity 0 to 1 plus 4 px rise, 150 ms, `--ease-out` |
| Hover fill | tens a day | `background-color` 150 ms `ease`, only under `(hover: hover) and (pointer: fine)` |
| Button press | every press | `scale(0.97)`, `transform` 160 ms `--ease-out` |
| Answer card appearing | each search | opacity only, 150 ms; never height, never position |
| Palette or menu, by pointer | occasional | from `scale(0.97)` and opacity 0, 150 ms `--ease-out`, from its trigger's origin; closes in 100 ms |
| Palette or menu, by keyboard | frequent | none |

- Curves: `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`, `--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1)`. Never `ease-in` for UI. Where the toolkit lacks a curve, implement it as an easing function rather than falling back to linear.
- Everything under 300 ms. Exits are faster than entries.
- Animate only `transform` and `opacity`. Never `all`, never height, width, padding or margin.
- Nothing scales from 0; start at 0.95 or higher.
- No stagger and no bounce in this app. It's a tool you use all day, not a showcase.
- Prefer transitions over keyframes for anything that can be interrupted.
- Reduced motion: keep opacity changes, remove every movement.

## Never

- Uppercase or letter-spaced eyebrow labels.
- Weights above 500.
- Borders, hairline rings or divider lines. Use a surface and a shadow.
- Gradients, glows, coloured or hard shadows.
- A coloured bar on the edge of a selected row or the current passage. Selection is a neutral fill.
- Icons in rounded boxes or circles, or an icon beside every label.
- Cards inside cards. A pane is not a card.
- Numbered markers on things that aren't a sequence.
- Status as a coloured dot or a check in a circle. Status is a short sentence.
- Monospace for paths or metadata.
- Animation on keyboard actions, stagger, or anything from `scale(0)`.
- Any hue: no accent colour, no coloured marks, no coloured status.

## Always

- Sentence case everywhere.
- Name a control by what it does: "Open in Obsidian", not "Open".
- A visible focus ring (`gray-12`, 2 px, offset 2 px) on every focusable element. Inside menus, where an outside ring would run past the edge, it sits inset (offset -2 px) over the row's fill.
- `:active` press feedback on everything pressable.
- Start from `gpui-component`'s widgets (ADR 0004) and restyle them through tokens instead of hand-rolling inputs, lists and menus.

## Review

- Reviews of UI changes use a table with Before, After and Why columns, one row per issue.
- Screenshot light, dark and a narrow window (about 800 px). Check against this file: clipped text, broken dark mode, anything on the Never list, and layout shifts while typing.
- Then do one pass that only deletes things.
- Look at motion again the next day, and in slow motion (5x duration) to catch easing and sync problems.
