# Vault search

A local-only desktop app that searches folders of Markdown notes by their words and by their meaning.

## Language

**Vault**:
Any folder of Markdown files the user adds to the app, whether or not Obsidian has ever opened it. A user can add several.
_Avoid_: Library, space, collection, workspace

**Note**:
One Markdown file inside a vault.
_Avoid_: Document, page, file

**Passage**:
The unit of search: a contiguous piece of one note, usually one heading's section, split further when that section is long. It is what the index stores and what a result shows.
_Avoid_: Chunk, snippet, section, block

**Heading path**:
The chain of headings above a passage inside its note, such as "Buffer pool > Eviction". Every passage carries its note's title and heading path.
_Avoid_: Breadcrumb, section path

**Current passage**:
The passage at the reader's reading line, about a third of the way down the view; the one the reader is taken to be reading. Related passages follow it.
_Avoid_: Active passage, focused passage

**Related passages**:
Passages from other notes in the same vault that are close to the current passage by meaning or by rare shared words, shown in the reader margin.
_Avoid_: Similar notes, suggestions, recommendations

**Link**:
A reference from one note to another note, heading or block, written as a wiki link (`[[note#heading|label]]`) or a relative Markdown link (`[label](note.md)`). Links resolve when followed; the index does not store them as a graph.
_Avoid_: Reference, backlink (backlinks are not in v1)

**Embed**:
A link prefixed with `!` (`![[note]]`, `![[image.png]]`) that shows the target's content inside the note. Embedded note text belongs to its own note in the index, never the host's.
_Avoid_: Transclusion, include

**Frontmatter**:
The YAML block at the top of a note. Keys named title, alias, aliases and tags are used for ranking and display; every other key is shown under Properties and usable as a filter. Obsidian calls it Properties.
_Avoid_: Metadata, header

**Embedding preset**:
A named choice of the model that turns passages and queries into vectors for meaning search. The static preset is the default and, in v1, the only one; Settings offers a choice once a second preset exists.
_Avoid_: Model setting, engine, backend

**Index**:
Everything the app stores about one vault so it can be searched: the word index and the vector index together. Each vault has its own, kept outside the vault.
_Avoid_: Database, cache, store
