# 41: Startup sequence and launch time

**What to build:** Sought launches complete and fast, as ticket 17 decided. Before the window opens: start the model thread, read the theme from the settings portal synchronously, read the manifest, tree and last note from disk, map the word index, add Inter from embedded bytes. The first frame shows the tree at the open note, an empty focused search box and the last note at its scroll position, or the moved-or-deleted sentence. After it: join the model, map vectors, rescan, start the watcher. GPUI appearance events are only a hint. Cut the GPU adapter probe (patch GPUI or remember the Vulkan driver).

**Blocked by:** 32 (Reader rendering), 36 (File tree and Files mode), 39 (Settings pane and multiple vaults)

**Status:** ready-for-agent

Spec: [spec.md](../spec.md)

- [ ] Window mapped within 200 ms warm at 20k notes and 250 ms cold at 100k on the reference machine, measured with the ticket 17 method
- [ ] No light flash on a dark desktop; no fallback font ever drawn
- [ ] Last mode, expanded folders and last note restored per vault
- [ ] GPU probe fix chosen for maintenance cost, with the reason recorded
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
- [ ] After coding: diff reviewed against the standards' review checklist, red flags and hard rules, and every failure fixed
