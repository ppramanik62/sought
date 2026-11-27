# Obsidian awareness

Type: grilling
Status: resolved
Blocked by: 07, 09, 13

## Question

How much of Obsidian's own syntax does Sought understand, given that nothing may assume a vault's structure and a vault Obsidian never opened must work just as well?

To decide:

1. **Wiki links.** Resolve `[[note]]`, `[[note|label]]`, `[[note#heading]]` and `[[note#^block]]` to notes and passages? Click to follow in the reader, adding to the trail? Unresolved links shown how?
2. **Aliases.** Frontmatter `aliases` already feed ranking (08) and the note finder (13). Anything more?
3. **Embeds.** Images render inline (13). What about `![[other-note]]` and `![[note#heading]]`: inline, a link, or a quoted block?
4. **Other syntax.** Tags (`#tag`), callouts, highlights (`==x==`), comments (`%%x%%`), and Dataview blocks: render, show as plain text, or hide?
5. **Opening in Obsidian.** `obsidian://open` needs the vault's name as Obsidian knows it. How is that found, and what happens when it doesn't match (09 falls back to the default app)?
6. **Plain vaults.** Which of the above also apply to Markdown links (`[x](other.md)`) in a vault with no `.obsidian` folder?

## Answer

Decided by grilling on 2026-11-27. Obsidian behaviour below is from its documented rules, not checked against a live install.

1. **Resolving links.** `[[target]]` tries the exact vault-relative path, then the filename case-insensitively; among several same-named notes, the one nearest the linking note's folder wins, then the shortest path. `#heading` resolves to a passage by heading path, `#^id` to the passage holding that block ID; a missing heading or block opens the note at the top. Links resolve on click against the index's path table. No link graph is stored in v1.
2. **Links in the reader.** Click opens the target in the reader and pushes the reading trail. `Ctrl+click` opens it in Obsidian or the default app (09). Unresolved links are muted with a dotted underline, not clickable, with the tooltip "No note named X in this vault". `https://` links open in the browser through `xdg-open`; the app itself makes no request.
3. **Embeds.** `![[note]]` and `![[note#heading]]` render inline as a quoted block: hairline left rule and a muted, clickable source line ("from Note › Heading"), one level deep; deeper embeds show as links. `![[note#^id]]` shows that one passage. Missing targets look like unresolved links. Embedded text is not indexed into the host note. Images render inline (13), resolve anywhere in the vault by rule 1, and follow `|width` capped at the text measure. PDF, audio and video embeds show one row with the filename that opens in the default app.
4. **Other syntax.**
   - Body `#tag`: muted text at reading size, no pill. Click runs a tag search.
   - Callouts `> [!type] Title`: a quiet block, hairline rule, title in weight 500, no per-type colour or icon. Foldable `-` callouts start collapsed.
   - `==highlight==`: a faint neutral-grey background, distinct from the accent of why-it-matched marks.
   - `%%comment%%`: hidden and not indexed.
   - `^block-id`: hidden, kept as an anchor.
   - ` ```dataview ` / `dataviewjs`: shown as a code block labelled "Dataview query (runs in Obsidian)", not indexed. Inline `key:: value` is plain text.
5. **Tags in search.** A `#tag` query term is a filter over frontmatter `tags` and body tags together; nested tags (`#area/sub`) match their parent (`#area`). Other query words rank inside the filter; `#tag` alone lists tagged notes, newest first. Body tags feed the same tag field 08 gave frontmatter tags. A tag needs a non-digit character; `#` inside a word or starting a heading is not a tag.
6. **Aliases.** `[[alias]]` stays unresolved, as in Obsidian. A note's aliases show as one muted 13 px line under its title ("Also: RAG, retrieval"), only when present. Ranking (08) and `Ctrl+P` (13) are unchanged.
7. **Index text.** A link is indexed as what the reader displays: its label, else the target name without path or `#` part. Raw link syntax (`[[`, `|`, `^id`) never enters the word index or the embedded text.
8. **Opening in Obsidian.** `obsidian://open?path=<absolute path>`, which needs no vault name and opens at the top of the note. If the vault folder is not in `obsidian.json`, that vault falls back to the default `.md` app with one sentence in its Settings (09's fallback).
9. **Plain vaults.** No gating on `.obsidian`: every rule applies everywhere. Relative Markdown links (`[x](other.md)`, URL-decoded, `#heading` to a passage) resolve against the linking note's folder and behave like wiki links. Links outside the vault or to non-Markdown files open in the default app.
10. **Reader header.** Title is frontmatter `title`, else the filename without `.md`; a leading H1 equal to it (case-insensitive) is not shown twice. A collapsed "Properties" row under the title expands to a 13 px muted key: value list (lists comma-separated, URLs as links); the open/closed state is remembered across notes. Malformed YAML shows as a raw code block.
11. **Margin links (15).** No "Linked" group in v1; backlinks need a stored link graph and are after v1.

