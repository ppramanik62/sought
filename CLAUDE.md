## Agent skills

### Issue tracker

Issues and specs live as local markdown files under `.scratch/<feature>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default triage labels, used as-is (`needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`). See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `CONTEXT.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

### Code standards

Check every code change against `docs/design-standards.md` twice. Its hard rules (marked must, never, hard limit) are not optional.

- **Before coding (the main check).** Read the whole file and settle the design against it first: types, interfaces (design it twice), error enums, limits and the allocation plan. Write no code until that's done.
- **After coding (to verify).** Review the diff against its review checklist, red flags and hard rules, then fix what fails before calling the work done.

### Design rules

Before any UI work (app, prototype or mockup), read `docs/ui-design.md` and screenshot the result against it before calling it done.
