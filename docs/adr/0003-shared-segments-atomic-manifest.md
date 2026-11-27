# Postings and vectors share immutable segments behind one manifest

Each batch of changed notes is written as one immutable segment holding both its postings and its vectors. A manifest lists the live segments and deleted passages, and a commit is an atomic rename of a new manifest after the segment files are flushed. The two indexes therefore cannot disagree, a crash leaves the previous manifest valid, and there is no log to replay.

## Considered Options

- A write-ahead log with mutable index files: rejected; it needs replay code and in-place edits for no gain at this scale.
