# 20: Engine interface, designed twice

**What to build:** The engine's public interface, decided before any engine code. Two very different designs are sketched and compared on how easy they are for the calling code (for example a handle with query operations, against a single command-in, event-out loop on the engine's own thread). The user picks one. The result is the doc-commented interface with empty bodies, covering every operation in the spec: open, attach the meaning model, sync, search, related, resolve link, tree, find note, parse note for reading, skipped notes.

**Blocked by:** 19 (Workspace and CI)

**Status:** ready-for-human

Spec: [spec.md](../spec.md)

- [ ] Both sketches and the comparison are written down, with the user's choice and why
- [ ] Every public type, function and field has a doc comment: behaviour, arguments, errors, panics, preconditions
- [ ] Engine error enums defined; errors defined out of existence where the spec says (unresolved link, skipped note, removing a gone vault); corrupt manifest handled like a crash; full disk keeps the old manifest; missing vault folder marks it disconnected
- [ ] ID types fixed: `u32` note, passage and segment IDs, `u64` offsets and hashes, as newtypes where they can be swapped by mistake
- [ ] Every limit from the spec's Engineering constraints is a named constant (placeholder value where it awaits measurement), with compile-time assertions of how they relate
- [ ] Allocation plan written: which buffers each hot path uses, sized at startup from the limits
- [ ] The engine is synchronous; where its threads live and how it batches external events is decided
- [ ] Before coding: design (types, interfaces, error enums, limits, allocation plan) checked against all of `docs/design-standards.md`
