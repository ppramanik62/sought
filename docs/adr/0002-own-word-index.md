# Build our own word index instead of using tantivy

The word index is our own, built on `fst` for the term dictionary and `roaring` for postings, rather than tantivy. Keeping the word index and the vector index committed together is the core of the design, and that is far simpler when one storage engine owns both; tantivy's own segments and commit points would have to be wrapped inside ours. At vault scale tantivy's hardest problems never come up. tantivy remains the fallback if ours misses the evaluation set or the performance targets.
