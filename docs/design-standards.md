# Design Standards

> These are the standards I follow for everything I build. They combine two sources. [TigerStyle](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/TIGER_STYLE.md), the coding style of the TigerBeetle database, gives the explicit rules: limits, assertions, allocation, naming down to the character. *A Philosophy of Software Design* by John Ousterhout gives the reasoning: what complexity is, where it comes from, and how design keeps it out. TigerStyle was written for Zig and the book for any language. Here both are rewritten for Rust and made my own. The goal is native, performant software that escapes the slop that's everywhere right now.

---

## How To Read This

Words like **must**, **never**, **hard limit** and **without exception** mark rules. Rules are not weighed case by case. They hold, and that is what makes them useful.

Everything else is guidance with one purpose: **less complexity**. Every guideline has limits, and any idea taken to its extreme ends somewhere bad. The "taking it too far" notes mark where a guideline stops helping. If a guideline doesn't reduce complexity in a given case, it doesn't apply there.

---

## The Essence Of Style

> “There are three things extremely hard: steel, a diamond, and to know one's self.” — Benjamin Franklin

Coding style is ever evolving. A constant give-and-take at the intersection of engineering and art. Numbers and human intuition. Reason and experience. First principles and knowledge. Precision and poetry. Just like music. A tight beat. A rare groove. Words that rhyme and rhymes that break. Biodigital jazz. These are the lessons learned along the way. The best is yet to come.

## Why Have Style?

Another word for style is design.

> “The design is not just what it looks like and feels like. The design is how it works.” — Steve Jobs

The design goals are safety, performance, and developer experience. In that order. All three are important. Good style advances these goals. Does the code make for more or less safety, performance or developer experience? That is why style matters.

Put this way, style is more than readability, and readability is table stakes, a means to an end rather than an end in itself.

> “...in programming, style is not something to pursue directly. Style is necessary only where understanding is missing.” — [Let Over Lambda](https://letoverlambda.com/index.cl/guest/chap1.html)

This document explores how these design goals apply to coding style. First, a word on the enemy, then on simplicity, elegance and technical debt.

## The Enemy: Complexity

The greatest limit on writing software is the ability to understand the systems being created. **Complexity is anything about a system's structure that makes it hard to understand and modify.** It is what a developer feels when trying to get something done, and it is not the same as size. A large system can be simple to work on, and a small one can be complex.

There are two ways to fight complexity:

- **Eliminate it** by making code simpler and more obvious, for example by removing special cases or naming things consistently.
- **Encapsulate it** with modular design, so that people can work on one part without facing the rest.

Two more things about complexity:

- **Weight it by how often it's touched.** Overall complexity is the complexity of each part multiplied by the time developers spend in that part. Complexity hidden where nobody ever looks is almost as good as gone.
- **Readers decide, not writers.** If you think your code is simple and others find it complex, it is complex. Find out why they struggle.

### Three symptoms

1. **Change amplification.** A simple change requires edits in many places.
2. **Cognitive load.** How much you need to know to complete a task. Fewer lines of code doesn't mean lower cognitive load. Sometimes more code is simpler.
3. **Unknown unknowns.** It isn't clear what must change, or what you need to know to change it safely. This is the worst of the three, because you only find out when bugs appear.

The goal is an **obvious** system: one where a developer can make a quick guess about what to do and be right.

### Two causes

1. **Dependencies.** Code can't be understood or changed on its own. Dependencies can't be eliminated, but they can be reduced and made simple and obvious. A dependency the compiler checks is far better than a hidden one.
2. **Obscurity.** Important information isn't obvious: a vague name, a variable without units, a hidden dependency, an inconsistency. Needing lots of documentation is often a sign the design isn't right.

Dependencies lead to change amplification and cognitive load. Obscurity leads to unknown unknowns.

### It accumulates

Complexity doesn't come from one big mistake. It builds up from hundreds of small dependencies and obscurities, each of which seems harmless. Once it has built up, fixing any single one makes little difference. The only defence is **zero tolerance**: sweat the small stuff.

## On Simplicity And Elegance

Simplicity is not a free pass. It's not in conflict with the design goals. It need not be a concession or a compromise.

Rather, simplicity is what brings the design goals together: the “super idea” that solves the axes simultaneously, to achieve something elegant.

> “Simplicity and elegance are unpopular because they require hard work and discipline to achieve” — Edsger Dijkstra

Contrary to popular belief, simplicity is also not the first attempt but the hardest revision. It's easy to say “let's do something simple”, but to do that in practice takes thought, multiple passes, many sketches, and still you may have to [“throw one away”](https://en.wikipedia.org/wiki/The_Mythical_Man-Month).

The hardest part, then, is how much thought goes into everything.

This mental energy is spent upfront, proactively rather than reactively, because when the thinking is done, what is spent on the design will be dwarfed by the implementation and testing, and then again by the costs of operation and maintenance.

An hour or day of design is worth weeks or months in production:

> “the simple and elegant systems tend to be easier and faster to design and get right, more efficient in execution, and much more reliable” — Edsger Dijkstra

## Technical Debt

What could go wrong? What's wrong? Which question would you rather ask? The former, because code, like steel, is less expensive to change while it's hot. A problem solved in production is many times more expensive than a problem solved in implementation, or a problem solved in design.

Since it's hard enough to discover showstoppers, when they are found, they are solved. Potential memcpy latency spikes and exponential complexity algorithms don't slip through.

> “You shall not pass!” — Gandalf

In other words, the policy is “zero technical debt”. Do it right the first time. This is important because the second time may not transpire, and because doing good work, that you can be proud of, builds momentum.

What ships is solid. It may lack crucial features, but what it has meets the design goals. This is the only way to make steady incremental progress, knowing that the progress made is indeed progress.

## Strategic Programming

**Working code isn't enough.**

- **Tactical programming** aims to get the current task working as fast as possible. Each shortcut seems reasonable, but together they make the system a mess, and then there's never time to clean it up. The extreme case is the **tactical tornado**: a prolific programmer who ships features fast and leaves a wake of damage that others must clean up.
- **Strategic programming** treats a great design as the primary goal, and that design also has to work. Most code is written by extending existing code, so the main job is to make future changes easy.

Design is never finished. Software is malleable, so design happens continuously over a system's whole life, and the first design for anything is rarely the best. Zero technical debt doesn't mean the design is frozen. It means every problem found gets fixed, and every change leaves the design better.

**Invest continually.** Spend about **10–20% of development time** on design improvements:

- **Proactive investments:** design it twice, imagine likely future changes, and write documentation.
- **Reactive investments:** when you find a design problem, fix it instead of patching around it.

The investment pays for itself within months. Tactical code is faster at first, then permanently slower.

Treat investment as something to do today. Each crunch is followed by another, and "after the deadline" becomes never.

**The increments of development are abstractions, not features.** Postpone an abstraction until a feature needs it. Once it's needed, design it properly, all at once, and make it somewhat general-purpose. Don't grow it one feature at a time.

### Design It Twice

Your first idea is unlikely to be the best. For every major decision, **sketch at least two radically different designs**, even if you're sure only one is reasonable, and compare them.

- For interfaces, judge mainly by **ease of use for the code that calls them**. Also ask which is simpler, more general, and allows a more efficient implementation.
- If none of the options is good, use their weaknesses to drive a new design, or combine their strengths.
- Apply it at every level: interface, implementation, module breakdown, user-facing features.
- It's cheap. An hour or two for a type, against days or weeks of implementation.
- Needing several attempts doesn't mean you aren't smart. The problems are hard, and that is what makes them worth working on.
- It trains your design judgement over time.

### Modifying Existing Code

Don't ask "what's the smallest change that works?" After each change, the system should look as if it had been **designed with that change in mind from the start**. Whenever you touch code, improve the design at least a little. If you're not making the design better, you're probably making it worse.

When the proper fix truly can't be afforded, look for something nearly as clean that costs less, or schedule the time to come back to it.

---

## Modules And Abstractions

A **module** is anything with an interface and an implementation: a function, a type, a Rust `mod`, a crate or a service.

- **The interface** is everything someone must know to use the module. It has a **formal** part the compiler checks (signatures, types, trait bounds) and an **informal** part that only documentation can describe (behaviour, ordering constraints, side effects, performance). The informal part is usually bigger.
- **An abstraction** is a simplified view that leaves out unimportant details. It can go wrong two ways: it can include details that don't matter, which adds cognitive load, or it can leave out details that do, which makes it a **false abstraction**.

Use **only a minimum of excellent abstractions**, and only where they make the best sense of the domain. Abstractions are [never zero cost](https://isaacfreund.com/blog/2022-05/). Every abstraction introduces the risk of a leaky abstraction. In Rust, every generic type parameter multiplies compiled code, every `dyn Trait` adds an indirect call, and every macro hides code from the reader. Prefer concrete types. Avoid writing `macro_rules!` and procedural macros unless they remove real, repeated pain. Every design element, whether an interface, argument, function, type or trait, has a cost, because someone has to learn it. It must remove more complexity than it adds.

### Modules should be deep

**Deep modules** have a lot of functionality behind a simple interface. Picture a rectangle: area is functionality, top edge is interface. Unix file I/O is the classic example, with five simple calls (`open`, `read`, `write`, `lseek`, `close`) hiding hundreds of thousands of lines.

**Shallow modules** have an interface almost as complex as their implementation, such as a one-line function that wraps a map insert. They add an interface to learn without hiding anything.

- The interface is the cost and the functionality is the benefit. More interfaces are not better.
- **Avoid classitis**, the belief that more, smaller types and functions are always better. Each one adds an interface and boilerplate, and together they produce system-level complexity.
- **Make the common case simple.** Most file access is sequential, so Unix made that the default and kept random access (`lseek`) out of the way. If most users need only a few features, the interface's effective complexity is only those features.

### Information hiding

Information hiding is the main technique for making modules deep. Each module wraps up a few design decisions (a data structure, a protocol, a file format, an assumption) that don't appear in its interface. This simplifies the interface and confines future changes to one module.

- **`pub(crate)` and private fields are not information hiding by themselves.** A getter and setter for every field expose it just as much as making it `pub`.
- **Partial hiding has value too.** A feature only a few callers need, kept behind separate functions, is mostly hidden.
- **Hide inside modules as well.** Give each private function one piece of knowledge, and keep each field used in as few places as possible.
- **Don't return internal data structures.** A `fn params(&self) -> &HashMap<String, String>` exposes the representation and leaves the work to the caller. `fn parameter(&self, name: &str)` and `fn parameter_u64(&self, name: &str)` hide the representation and do the work.
- **Making a module slightly bigger often improves hiding.** Reading and parsing a network request belong together, because you can't find the end of a request without parsing its headers.

**Information leakage** is when one design decision is reflected in several modules, so changing it means changing all of them. Leakage through a shared file format that no interface mentions is worse than leakage through an interface, because nobody can see it. When you find leakage, reorganize so the knowledge lives in one place. Merge the modules, or pull the knowledge into a new module, but only if that module can have a simple interface.

**Temporal decomposition** is a common cause of leakage: structuring code around the order things happen in (read the file, modify it, write it). The reader and writer both end up knowing the format. **Design modules around the knowledge each task needs, not the order tasks run in.**

**Defaults.** Modules you design should do the right thing without being asked. Give every setting a sensible default that callers never need to know about, such as a response that fills in its own protocol version and date. The best features are the ones you get without knowing they exist. This is the designer's side of the boundary. The caller's side is the rule to [pass options explicitly](#explicit-options) to code you don't own, because its defaults can change underneath you.

**Taking it too far:** never hide information that callers really need. If different uses need different settings, expose them. Still, a module that tunes itself is better than one that exposes knobs.

### Somewhat general-purpose

The functionality should meet today's needs, but the interface shouldn't be tied to them.

For example, a text buffer for an editor with `backspace(cursor)`, `delete(cursor)` and `delete_selection(selection)` is shallow and leaks UI concepts into the text layer. A general interface is simpler and needs less code:

```rust
impl Text {
    fn insert(&mut self, position: Position, text: &str) { ... }
    fn delete(&mut self, start: Position, end: Position) { ... }
    fn position_offset(&self, position: Position, offset_chars: i64) -> Position { ... }
}

// Backspace, written in the UI layer, where its behaviour is obvious:
text.delete(text.position_offset(cursor, -1), cursor);
```

The special-purpose `backspace` was a false abstraction, because UI developers need to know exactly what it deletes.

Questions to ask:

- **What is the simplest interface that covers all my current needs?** Fewer functions with the same capability usually means more general. But not if each function gains lots of arguments.
- **In how many situations will this function be used?** A function built for exactly one use is a red flag.
- **Is this API easy to use for my current needs?** If using it takes lots of extra code, it's too general or too low-level.

### Different layer, different abstraction

In a well-designed system each layer offers a different abstraction from the layers above and below it (file → block cache → device driver, reliable byte stream → best-effort packets). Adjacent layers with similar abstractions are a red flag.

- **Pass-through functions** do little but call another function with a similar signature. They make modules shallower and couple them together, and they signal confused responsibilities. Fix by exposing the lower module directly, redistributing functionality, or merging the two.
- **Same signatures are fine when each adds real functionality.** A **dispatcher** chooses which function handles a request. Several implementations of one trait reduce cognitive load, and the more implementations a trait has, the deeper it is.
- **Wrapper types (decorators)** tend to be shallow and full of pass-throughs. Before writing one, consider adding the feature to the base type, merging it with the use case, merging it with an existing wrapper, or building it as a standalone type.
- **Interface should differ from implementation.** Storing text as lines doesn't mean the API should be line-based. A character-range API over line storage is deeper.
- **Pass-through variables** are threaded through a long chain of functions that don't use them. Don't use globals: they break running two instances in one process, which tests need. Put system-wide state in a **context** struct, stored in the major objects that need it and passed only to constructors. Keep contexts disciplined so they don't become a grab bag of hidden dependencies, and make their fields immutable where possible. Singletons with unique types, like a clock or a tracer, are threaded through constructors positionally, from the most general to the most specific.

### Pull complexity downward

**It is more important for a module to have a simple interface than a simple implementation.** Most modules have more users than developers, so it's better for the developer to suffer.

The tempting opposite is to return an error when unsure, or to add a config parameter when you don't know the right policy. Both push the problem onto every caller or every operator.

- **Configuration parameters move complexity up.** Before adding one, ask: "Will users be able to choose a better value than I can here?" Often the module can compute it, for example deriving a retry interval from measured response times, which also adapts as conditions change. When you must add a parameter, give it a good automatic default.
- **Taking it too far:** pulling complexity down makes sense when it's closely related to the module's existing functionality, simplifies much of the rest of the system, and simplifies the module's interface. Putting UI behaviour in a text buffer fails all three tests and is just leakage.

### Together or apart?

Splitting has costs of its own: more components and interfaces, code to manage them, physical separation of related code, and duplication. Separation is good only when the pieces really are independent.

Signs that two pieces belong together:

- they **share information** (both depend on a document's syntax)
- they are **always used together**, in both directions (a block cache uses a hash table, but hash tables are used without caches, so keep them apart)
- they **overlap conceptually** under one simple category
- you **can't understand one without the other**

Rules:

- **Bring together if information is shared.**
- **Bring together if it simplifies the interface,** for example when one combined module can do things automatically, like buffering by default.
- **Bring together to eliminate duplication.** Factor out repeated code if the snippet is long and the extracted function's signature is simple. Or restructure so the code runs in only one place.
- **Separate general-purpose and special-purpose code.** Lower layers should be general, and special-purpose code moves up. An undo system shows the pattern: a general `History` that stores actions and group markers, special-purpose `Action` implementations that live with what they undo, and the grouping policy in high-level code. None of the three needs to understand the others.
- **But don't over-separate.** A separate type or function used in exactly one place, which forces readers to flip back and forth, adds interfaces and documentation for nothing. Inline it.

### Traits, composition and exposure

- **Traits as interfaces are good.** A trait with many implementations captures what they have in common and hides what differs, which is the heart of abstraction.
- **Default methods on traits are implementation inheritance.** They create dependencies between the trait and every implementor. Use them sparingly, prefer composition with small helper types, and keep state owned by one side.
- **Don't expose fields.** `pub` fields, and getters and setters for every field, make the representation part of the interface.
- **Design patterns are good when they fit.** Don't force a problem into a pattern. More patterns doesn't mean a better design.
- **Judge any new paradigm, library or trend by one question:** does it really reduce complexity?

---

## Safety

> “The rules act like the seat-belt in your car: initially they are perhaps a little uncomfortable, but after a while their use becomes second-nature and not using them becomes unimaginable.” — Gerard J. Holzmann

[NASA's Power of Ten — Rules for Developing Safety Critical Code](https://spinroot.com/gerard/pdf/P10.pdf) will change the way you code forever. Rust's compiler already enforces some of what these rules ask for, such as memory safety, no data races and handled `Result`s. The rest takes discipline. To expand:

- Use **only very simple, explicit control flow** for clarity. **Do not use recursion** to ensure that all executions that should be bounded are bounded. Watch for hidden recursion too: dropping a long `Box`-linked list recurses and can overflow the stack. Short iterator chains are fine, but write a plain `for` loop when the chain has early exits or no clear bound.

- **Put a limit on everything** because, in reality, this is what to expect—everything has a limit. For example, all loops and all queues must have a fixed upper bound to prevent infinite loops or tail latency spikes. This follows the [“fail-fast”](https://en.wikipedia.org/wiki/Fail-fast) principle so that violations are detected sooner rather than later. Where a loop cannot terminate (e.g. an event loop), this must be asserted.

- Use explicitly-sized types like `u32` and `u64` for everything that is stored, serialized or sent over the network. Rust requires `usize` for indexing, so use `usize` only at the point of indexing. **Do not use `as` for numeric casts**, because it truncates silently. Use `From` where the conversion can't fail, and `u32::try_from(x).expect("why it fits")` where it can.

- **Integer overflow must never be silent.** Rust checks overflow in debug builds but wraps in release builds. Set `overflow-checks = true` in `[profile.release]`. Where wrapping is intended, say so with `wrapping_add` and friends. Where overflow is an operating error, use `checked_add` and handle the `None`.

- **Assertions detect programmer errors. Unlike operating errors, which are expected and which must be handled, assertion failures are unexpected. The only correct way to handle corrupt code is to crash. Assertions downgrade catastrophic correctness bugs into liveness bugs. Assertions are a force multiplier for discovering bugs by fuzzing.**

  - **Use `assert!`, not `debug_assert!`.** `debug_assert!` disappears from release builds, which is exactly where the bugs that matter happen. Set `panic = "abort"` in the release profile so that a failed assertion really crashes, and never catch panics with `catch_unwind`.

  - **Assert all function arguments and return values, pre/postconditions and invariants.** A function must not operate blindly on data it has not checked. The purpose of a function is to increase the probability that a program is correct. Assertions within a function are part of how functions serve this purpose. The assertion density of the code must average a minimum of two assertions per function.

  - **[Pair assertions](https://tigerbeetle.com/blog/2023-12-27-it-takes-two-to-contract).** For every property you want to enforce, try to find at least two different code paths where an assertion can be added. For example, assert validity of data right before writing it to disk, and also immediately after reading from disk.

  - On occasion, you may use a blatantly true assertion instead of a comment as stronger documentation where the assertion condition is critical and surprising.

  - Split compound assertions: prefer `assert!(a); assert!(b);` over `assert!(a && b);`. The former is simpler to read, and provides more precise information if the condition fails.

  - Use an `if` to assert an implication: `if a { assert!(b); }`.

  - **Assert the relationships of compile-time constants** as a sanity check, and also to document and enforce subtle invariants or type sizes, for example `const _: () = assert!(size_of::<Header>() == 128);`. Compile-time assertions are extremely powerful because they are able to check a program's design integrity _before_ the program even executes.

  - **The golden rule of assertions is to assert the _positive space_ that you do expect AND to assert the _negative space_ that you do not expect** because where data moves across the valid/invalid boundary between these spaces is where interesting bugs are often found. This is also why **tests must test exhaustively**, not only with valid data but also with invalid data, and as valid data becomes invalid.

  - Let the compiler guard the negative space too. **Don't use a `_ =>` wildcard when matching on your own enums.** List every variant, so that adding a new one fails to compile until every `match` decides what to do with it.

  - Assertions are a safety net, not a substitute for human understanding. With simulation testing, there is the temptation to trust the fuzzer. But a fuzzer can prove only the presence of bugs, not their absence. Therefore:
    - Build a precise mental model of the code first,
    - encode your understanding in the form of assertions,
    - write the code and comments to explain and justify the mental model to a reader,
    - and use deterministic simulation and fuzzing as the final line of defense, to find bugs in your understanding of code.

- Allocate memory at startup. **Avoid allocating (or freeing and reallocating) memory after initialization.** This avoids unpredictable behavior that can significantly affect performance. As a second-order effect, experience shows that this also makes for more efficient, simpler designs that are more performant and easier to maintain and reason about, compared to designs that do not consider all possible memory usage patterns upfront as part of the design. Rust makes this harder than it looks, because `Vec::push`, `format!`, `to_string()` and `collect()` all allocate quietly. Size collections with `Vec::with_capacity` at startup and `assert!(items.len() < items.capacity())` before pushing. In tests, a global allocator that panics after startup catches the allocations you missed.

- Prefer **indices over references** for long-lived relationships between objects. A `u32` index into a buffer allocated at startup fits the rule above, keeps lifetimes out of signatures, and can be checked with an assertion. Avoid `Rc<RefCell<T>>` and `Arc<Mutex<T>>` in core logic. `RefCell` turns a borrow mistake into a runtime panic, and a lock hides control flow.

- **Forbid `unsafe` by default** with `#![forbid(unsafe_code)]`. Where `unsafe` is truly needed, keep it in one small module, write a `// SAFETY:` comment above every block explaining why it is sound, and assert the conditions that comment relies on.

- Declare variables at the **smallest possible scope**, and **minimize the number of variables in scope**, to reduce the probability that variables are misused. Shadow a variable only when converting the same value, as in `let id = u32::try_from(id)?;`. Shadowing an unrelated value under an old name is a misuse waiting to happen.

- Appreciate, from day one, **all compiler warnings at the compiler's strictest setting**. Configure lints once in the `[lints]` table of `Cargo.toml`, turn on `clippy::pedantic`, and deny warnings in CI with `RUSTFLAGS="-D warnings"`. Lints worth enabling on top: `unwrap_used`, `as_conversions`, `arithmetic_side_effects`, `undocumented_unsafe_blocks` and `large_types_passed_by_value`.

- Whenever your program has to interact with external entities, **don't do things directly in reaction to external events**. Instead, your program should run at its own pace. Not only does this make your program safer by keeping the control flow of your program under your control, it also improves performance for the same reason (you get to batch, instead of context switching on every event). Additionally, this makes it easier to maintain bounds on work done per time period.

### Functions

There's a sharp discontinuity between a function fitting on a screen, and having to scroll to see how long it is. For this physical reason there is a **hard limit of 70 lines per function**. Art is born of constraints.

The limit is a ceiling, not a target. **Below it, length alone is never a reason to split.** A 60-line function with a simple signature that reads top to bottom is deep, and that's good. Splitting adds interfaces and scatters related code. **Each function should do one thing and do it completely**, behind an interface much simpler than its body.

There are many ways to cut a wall of code into chunks of 70 lines, but only a few splits will feel right. Some rules of thumb:

- Good function shape is often the inverse of an hourglass: a few parameters, a simple return type, and a lot of meaty logic between the braces.
- Centralize control flow. When splitting a large function, try to keep all `match`/`if` statements in the "parent" function, and move non-branchy logic fragments to helper functions. Divide responsibility. All control flow should be handled by _one_ function, the rest shouldn't care about control flow at all. In other words, ["push `if`s up and `for`s down"](https://matklad.github.io/2023/11/15/push-ifs-up-and-fors-down.html).
- Similarly, centralize state manipulation. Let the parent function keep all relevant state in local variables, and use helpers to compute what needs to change, rather than applying the change directly. Keep leaf functions pure.
- **The best split extracts a cleanly separable subtask.** Someone reading the helper shouldn't need to know the parent, and someone reading the parent shouldn't need to read the helper's body. Such helpers tend to be general-purpose.
- **Splitting one public function into two is rarer.** Do it only when the original tried to do unrelated things. Each new interface must be simpler, and most callers should need only one of them.
- **Join functions** when that turns two shallow functions into one deep one, removes duplication or intermediate data, or keeps knowledge in one place.
- **Never create conjoined functions.** If you have to flip between two pieces of code to understand either one, the split was wrong.

### Conditions

- Compound conditions that evaluate multiple booleans make it difficult for the reader to verify that all cases are handled. Split compound conditions into simple conditions using nested `if/else` branches. Split complex `else if` chains into `else { if { } }` trees. This makes the branches and cases clear. Again, consider whether a single `if` does not also need a matching `else` branch, to ensure that the positive and negative spaces are handled or asserted.

- Negations are not easy! State invariants positively. When working with lengths and indexes, this form is easy to get right (and understand):

  ```rust
  if index < count {
      // The invariant holds.
  } else {
      // The invariant doesn't hold.
  }
  ```

  This form is harder, and also goes against the grain of how `index` would typically be compared to `count`, for example, in a loop condition:

  ```rust
  if index >= count {
      // It's not true that the invariant holds.
  }
  ```

### Explicit options

**Explicitly pass options to library functions at the call site, instead of relying on the defaults**. For example, write `OpenOptions::new().read(true).write(true).create(false).truncate(false).open(path)` over `File::open(path)` when the open mode matters, and spell out every field of a library's config struct rather than finishing with `..Default::default()`. This improves readability but most of all avoids latent, potentially catastrophic bugs in case the library ever changes its defaults.

---

## Errors And Special Cases

All errors must be handled. An [analysis of production failures in distributed data-intensive systems](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-yuan.pdf) found that the majority of catastrophic failures could have been prevented by simple testing of error handling code.

> “Specifically, we found that almost all (92%) of the catastrophic system failures are the result of incorrect handling of non-fatal errors explicitly signaled in software.”

Error handling is also one of the worst sources of complexity. Error-handling code is harder to write than normal code. Recovery creates new error cases of its own. And because errors are rare, the code rarely runs and is probably broken: code that hasn't been executed doesn't work. So do two things at once: **handle every error, and keep the number of places that must handle errors as small as possible.**

There are two kinds of error:

- **Programmer errors** are bugs. They are caught by assertions and crash the program.
- **Operating errors** are expected: I/O fails, peers misbehave, input is invalid. They must be handled.

### Don't create errors you don't need

Defensive code that rejects anything slightly odd creates errors that every caller must handle. Returning an error is easy and handling it is hard, and if you don't know what to do, the caller probably doesn't either. Every error variant is part of the interface and makes it shallower.

Four techniques reduce the places that must handle errors:

1. **Define errors out of existence.** Change the semantics so the error can't happen. "Delete this variable" fails if it doesn't exist, but "make sure this variable doesn't exist" can't fail. Unix lets you delete an open file and frees it when the last handle closes, where Windows refuses. A substring function that returns whatever overlaps the requested range never fails. Simpler APIs cause fewer bugs than error checks catch.
2. **Mask errors.** Handle the condition low in the system so higher layers never see it, as TCP does by resending lost packets. This is pulling complexity downward.
3. **Aggregate errors.** Let many errors travel up with `?` to a single handler. A server's request loop can turn every request error into an error response, using a message built where the error happened. Define one "abort this request" error, caught at the request loop, separate from errors that are fatal to the whole system. Use `?` deliberately: each layer either handles an error itself or passes it up to the handler that aggregates it.
4. **Crash.** For errors that are rare and can't really be recovered from (internal inconsistency, often out of memory, sometimes I/O errors), print diagnostics and abort. Rust already aborts when allocation fails. Whether crashing is acceptable depends on the application: a replicated store must recover instead. Turning several rare failures into one well-tested recovery path, such as treating a corrupted record like a crashed node, means less recovery code, and the code that remains gets exercised more.

**Design special cases out of existence too.** A selection that always exists but may be empty removes every "no selection" check. Special cases make code full of `if`s, which is both harder to read and slower.

**Taking it too far:** only define away or mask what callers don't need to know. A network module that silently swallows every error makes reliable applications impossible. Hide what's unimportant, and expose what's important.

### Rust specifics

Rust won't let you ignore a `Result`, but it makes escaping one easy.

- **Don't use `unwrap()`.**
- Use `expect("why this can't fail")` only for programmer errors, where the message documents the invariant.
- Treat `let _ =` on a `Result` as a decision that needs a comment.
- Don't pass errors up with `?` without asking whether this layer should handle them.
- Give each module its own error `enum` so callers can match on every case, rather than a catch-all like `Box<dyn Error>`.

---

## Performance

> “The lack of back-of-the-envelope performance sketches is the root of all evil.” — Rivacindela Hudsoni

**Clean design and high performance go together.** Simple code is usually fast. Fewer special cases mean fewer checks, and deep modules do more work per call and cross fewer layers.

### In design

- Think about performance from the outset, from the beginning. **The best time to solve performance, to get the huge 1000x wins, is in the design phase, which is precisely when nothing can be measured or profiled.** It's also typically harder to fix a system after implementation and profiling, and the gains are less. So you have to have mechanical sympathy. Like a carpenter, work with the grain.

- **Perform back-of-the-envelope sketches with respect to the four resources (network, disk, memory, CPU) and their two main characteristics (bandwidth, latency).** Sketches are cheap. Use sketches to be “roughly right” and land within 90% of the global maximum.

- **Know what's expensive:**
  - network round trips (10–50 µs within a datacenter, 10–100 ms across wide areas)
  - storage I/O (milliseconds for disk, 10–100 µs for flash)
  - dynamic memory allocation
  - cache misses (hundreds of instruction times)

  Build a micro-benchmark harness early so that measuring a single operation takes minutes, and learn the numbers.

- Optimize for the slowest resources first (network, disk, memory, CPU) in that order, after compensating for the frequency of usage, because faster resources may be used many times more. For example, a memory cache miss may be as expensive as a disk fsync, if it happens many times more.

- **Choose designs that are naturally efficient.** Don't micro-optimize every line, but don't ignore performance either, or the system ends up 5–10× slower through a thousand small cuts with no single fix. When two options are equally simple, take the cheaper one: a `HashMap` over a `BTreeMap` unless you need ordering, and a `Vec<T>` over a `Vec<Box<T>>`.

- **When speed costs complexity:**
  - Accept it if the complexity is small and hidden behind the interface.
  - Postpone it if it's large or changes interfaces.
  - Do it up front if you have clear evidence it matters.

- Distinguish between the control plane and data plane. A clear delineation between control plane and data plane through the use of batching enables a high level of assertion safety without losing performance. TigerBeetle's [talk on Zig SHOWTIME](https://youtu.be/BH2jvJ74npM?t=1958) shows examples.

- Amortize network, disk, memory and CPU costs by batching accesses.

- Let the CPU be a sprinter doing the 100m. Be predictable. Don't force the CPU to zig zag and change lanes. Give the CPU large enough chunks of work. This comes back to batching.

- Be explicit. Minimize dependence on the compiler to do the right thing for you.

  In particular, extract hot loops into stand-alone functions that take slices and primitive arguments instead of `&self`. That way, the compiler doesn't need to prove that it can cache struct's fields in registers, and a human reader can spot redundant computations easier.

### In tuning

- **Measure before modifying.** Intuition about performance is unreliable, even for experts. Measure deeply enough to find a few specific hot spots, and keep a baseline. **Back out any change that doesn't measurably help** unless it also simplifies the code. Complexity without speed has no place in the codebase.
- **Look for a fundamental fix first:** a cache, a better algorithm, batching, a different architecture.
- **Otherwise, design around the critical path:**
  1. Imagine the least code that could handle the common case, ignoring the existing structure (the "ideal").
  2. Find a clean design that comes as close to the ideal as possible.
  3. Remove special cases from the critical path, ideally with **one `if` at the top that catches every special case** and sends it off the fast path.

  Done well, this makes code both faster and smaller.

---

## Developer Experience

> “There are only two hard things in Computer Science: cache invalidation, naming things, and off-by-one errors.” — Phil Karlton

### Naming Things

Names are documentation. A mediocre name costs little on its own, but complexity is incremental. One variable named `block`, which sometimes meant a block within a file and sometimes a block on disk, once took six months to find as the cause of data corruption.

- **Get the nouns and verbs just right.** Great names are the essence of great code, they capture what a thing is or does, and provide a crisp, intuitive mental model. They show that you understand the domain. Take time to find the perfect name, to find nouns and verbs that work together, so that the whole is greater than the sum of its parts.

- **Create an image.** Ask whether someone seeing the name alone, with no declaration or docs, could guess what it refers to. Two or three words is the practical limit, so pick the most important ones.

- **Be precise.** `count()` → count of what? `x`/`y` for a position in text → `char_index`/`line_index`. `blink_status` → `cursor_visible`. **Boolean names must be predicates.** Don't name a variable `result` in a function that returns nothing. But don't be too specific either: call an argument `range`, not `selection`, when any range works.

- Follow Rust's naming conventions, which the compiler's lints already enforce: `snake_case` for functions, variables, modules and file names, `UpperCamelCase` for types and traits, `SCREAMING_SNAKE_CASE` for constants. The underscore is the closest thing programmers have to a space, and helps to separate words and encourage descriptive names.

- Do not abbreviate variable names, unless the variable is a primitive integer type used as an argument to a sort function or matrix calculation, or a loop index whose whole loop fits on the screen. For loop indexes, always use `i` for the outer loop and `j` for the inner one. The further a name's uses are from its declaration, the longer and more descriptive it must be. Use long form arguments in scripts: `--force`, not `-f`. Single letter flags are for interactive usage.

- Treat acronyms as words in type names (`HttpClient`, not `HTTPClient`), as the Rust standard library does.

- For the rest, follow the [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/).

- Add units or qualifiers to variable names, and put the units or qualifiers last, sorted by descending significance, so that the variable starts with the most significant word, and ends with the least significant word. For example, `latency_ms_max` rather than `max_latency_ms`. This will then line up nicely when `latency_ms_min` is added, as well as group all variables that relate to latency.

- Infuse names with meaning. For example, `file: File` is a good, if boring name, but `log_file: File` and `snapshot_file: File` are excellent. They tell the reader what each file is for and how it will be used.

- **Use names consistently.** Always use the common name for its purpose, never use it for anything else, and keep the purpose narrow enough that every variable with that name behaves the same.

- When choosing related names, try hard to find names with the same number of characters so that related variables all line up in the source. For example, as arguments to a memcpy function, `source` and `target` are better than `src` and `dest` because they have the second-order effect that any related variables such as `source_offset` and `target_offset` will all line up in calculations and slices. This makes the code symmetrical, with clean blocks that are easier for the eye to parse and for the reader to check.

- When a single function calls out to a helper function or callback, prefix the name of the helper function with the name of the calling function to show the call history. For example, `read_sector()` and `read_sector_callback()`.

- Callbacks go last in the list of parameters. This mirrors control flow: callbacks are also _invoked_ last.

- _Order_ matters for readability (even if it doesn't affect semantics). On the first read, a file is read top-down, so put important things near the top. The `main` function goes first.

  The same goes for types. Put the main type first, followed directly by its `impl` block, and supporting types below them. Inside a struct, list fields from most to least important:

  ```rust
  pub struct Tracer {
      time: Time,
      process_id: ProcessId,
  }

  impl Tracer {
      pub fn new(time: Time, process_id: ProcessId) -> Tracer {
          ...
      }
  }

  struct ProcessId {
      cluster: u128,
      replica: u8,
  }
  ```

  At the same time, not everything has a single right order. When in doubt, consider sorting alphabetically, taking advantage of big-endian naming.

- Don't overload names with multiple meanings that are context-dependent. For example, if a system already uses _commit_ for one of its internal protocols, don't also call a user-facing operation a commit. Readers will mix up the two, and so will the code.

- Think of how names will be used outside the code, in documentation or communication. For example, a noun is often a better descriptor than an adjective or present participle, because a noun can be directly used in correspondence without having to be rephrased. Compare `store.compaction` vs `store.compacting`. The former can be used directly as a section header in a document or conversation, whereas the latter must be clarified. Noun names compose more clearly for derived identifiers, e.g. `config.compaction_max`.

- Rust has no named arguments. When arguments can be mixed up, use a **newtype** so the compiler catches the swap: `fn copy(source: Offset, target: Offset, size: ByteCount)` instead of three `u64`s. When a function takes many settings, pass an options struct with named fields. If an argument is an `Option`, name it so that the meaning of `None` at the call site is clear.

- **A name that's hard to pick is a design signal.** If no precise, intuitive, short name comes to mind, the thing itself probably isn't cleanly defined. Perhaps one variable is doing two jobs.

- Readability is decided by readers. If people say your names are cryptic, they are.

### Comments And Documentation

Comments capture what was in the designer's mind but couldn't be written in code. **Without comments, you can't hide complexity.** Only the formal interface lives in code. Behaviour, rationale, units and when to call something don't. If users must read a function's body to use it, there is no abstraction.

None of the usual excuses hold. "Good code is self-documenting" only covers the formal interface. "There's no time" doesn't hold up, because typing is perhaps 10% of development time, and good comments add at most about that. "Comments go stale" only happens when they sit far from the code or are duplicated. "Most comments are worthless" is a skill problem, and this section is the fix.

- **Always motivate, always say why**. Never forget to say why. Because if you explain the rationale for a decision, it not only increases the hearer's understanding, and makes them more likely to adhere or comply, but it also shares criteria with them with which to evaluate the decision and its importance. Code alone is not documentation. Use comments to explain why you wrote the code the way you did. Show your workings.

- Don't forget to say how. For example, when writing a test, think of writing a description at the top to explain the goal and methodology of the test, to help your reader get up to speed, or to skip over sections, without forcing them to dive in.

- Comments are sentences, with a space after the slash, with a capital letter and a full stop, or a colon if they relate to something that follows. Comments are well-written prose describing the code, not just scribblings in the margin. Comments after the end of a line _can_ be phrases, with no punctuation.

- **Use rustdoc conventions.** `//!` documents a module or crate, `///` documents an item, and `// ` is for implementation comments.

- **Every public and private type, every field and every function gets a doc comment.** The rare exception is a declaration so obvious there is nothing to add, but it's easier to comment everything than to argue about which ones need it.

- **Comments describe what isn't obvious from the code.** Test: could someone who has never seen the code write this comment by looking at the line next to it? If yes, delete it or rewrite it. Don't reuse the words in the name. "Normalize the resource name" on `normalize_resource_name` says nothing.

- **Comments work at a different level from the code:**
  - **Lower-level comments add precision.** Put them on declarations. Say the units, whether bounds are inclusive or exclusive, what `None` means, who owns or releases a resource, and what invariants always hold. Describe what a variable *is* (nouns), not how it gets changed (verbs).
  - **Higher-level comments add intuition.** Say what a block of code is trying to do, why it runs, and how execution gets here. Ask yourself: what's the simplest thing I can say that explains all of this code?

- **Interface comments and implementation comments are separate.** If the interface comment has to describe the implementation, the module is shallow.
  - **A type's comment:** the abstraction it provides, what each instance represents, and its limitations (for example, single-threaded).
  - **A function's comment:**
    1. one or two sentences on its behaviour as callers see it
    2. each argument and the return value, precisely, with constraints and dependencies between arguments
    3. side effects
    4. the errors it can return (an `# Errors` section), when it panics (`# Panics`), and what makes it sound (`# Safety` for `unsafe fn`)
    5. preconditions (minimize these, but document the ones that remain)

    A caller should never need to read the body.

- **Implementation comments say what and why, not how.**
  - Most short functions need none.
  - In longer ones, put a short comment before each major block, and before any complex loop to say what one iteration does.
  - Explain **why** for tricky code and non-obvious fixes. Point to an issue instead of repeating it.
  - Comment a local variable only when it's used across a long stretch of code.

- **Cross-module decisions** go where developers will trip over them. For example, the enum that every new error kind must be added to can list all the other places to update. When no such place exists, keep a central **design notes** file with labelled sections, and leave short `// See "X" in design notes.` pointers in the code.

- **Write the comments first.** Comments written later never get written, or are rushed and just repeat the code after the reasoning is forgotten. The process:
  1. Write the type's doc comment.
  2. Write signatures and doc comments for the main functions, leaving the bodies empty.
  3. Iterate until the structure feels right.
  4. Declare and comment the important fields.
  5. Fill in the bodies, adding implementation comments as you go. Write each new function's doc comment before its body.

  This gives better comments and a **better design**. Comments are the canary in the coal mine of complexity: **if something needs a long comment to describe completely, its abstraction is wrong.** Looking for the shortest complete description is how the best design is found.

- **Keep comments maintainable:**
  - Put them next to the code they describe, and push implementation comments down to the narrowest scope they cover. The farther a comment is from its code, the more abstract it should be. Higher-level comments are also the easiest to maintain, because small code changes don't invalidate them.
  - Document each decision exactly once, in the most obvious place, and point to it from elsewhere.
  - Don't re-explain a called function at the call site, because that is its doc comment's job.
  - Link to external documentation (protocols, specs, manuals) instead of copying it.
  - Before every commit, **check the diff** and make sure each change is reflected in the docs. This also catches leftover debug code and TODOs.

- **Write descriptive commit messages** that inform and delight the reader, because your commit messages are being read. Note that a pull request description is not stored in the git repository and is invisible in `git blame`, and therefore is not a replacement for a commit message. And the commit message is not a replacement for a comment: if future developers will need the information, such as why a subtle fix exists, it goes in the code too, or someone will undo the fix.

- **"Obvious" means obvious to a first-time reader, not to you.** If a reader, including your future self, finds something unclear, don't argue. Fix it with better code or a better comment.

### Code Should Be Obvious

Obvious code can be read quickly, and the reader's first guesses are right. **Software should be designed for ease of reading, not ease of writing.**

- **Use whitespace.** Separate the major blocks of a function with blank lines, and start each block with a comment.
- **Use named structs, not tuples or generic pairs,** for anything that crosses a function boundary. `(u64, bool)` tells the reader nothing, while `struct Vote { term: u64, granted: bool }` documents itself.
- **Don't hide the concrete type** behind `Box<dyn Trait>` or `impl Trait` when its behaviour (performance, thread-safety, ordering) matters to the reader.
- **Event-driven and callback code is hard to follow.** Each handler's comment must say when and from where it is invoked.
- **Code that violates reader expectations must be documented,** such as a constructor that spawns threads that outlive `main`.

There are three ways to give readers the information they need:

1. Reduce what they need to know, through abstraction and removing special cases.
2. Reuse what they already know, through conventions and meeting expectations.
3. Show it in the code, through names and comments.

### Consistency

Consistency gives you leverage: learn it once, apply it everywhere. It also reduces mistakes, because familiar-looking code really does behave the familiar way. Apply it to names, coding style, interfaces with several implementations, design patterns, and invariants.

- **Document** the conventions. This file is the main one, and local conventions such as invariants are documented in the code they govern.
- **Enforce** them with automated checks that block commits, such as `rustfmt`, `clippy` and custom lints. Tools are better at remembering rules than people.
- **Review every diff as a stranger would**, and be nit-picky. Small inconsistencies are how conventions erode.
- **When in Rome, do as the Romans do.** Before writing new code, look at how the code around it does things, and follow that.
- **Don't change an existing convention** just because you have a better idea. Consistency is usually worth more than the improvement. Change one only if you have significant new information and the new way is worth migrating every existing use, so that afterwards no trace of the old convention remains.
- **Taking it too far:** different things should look different. Forcing dissimilar things into the same name or pattern creates confusion. Consistency only works when "if it looks like an x, it really is an x."

### Cache Invalidation

- Don't duplicate variables or take aliases to them. The borrow checker already stops two mutable references to the same value, but it can't stop you from keeping a copy of state that drifts out of sync with the original, such as a cached `len` next to a `Vec`. Don't call `.clone()` just to satisfy the borrow checker. Reshape the data instead.

- Pass large types by reference (`&T`), not by value. In Rust a move is a memcpy, and a `Copy` type is copied without anyone noticing. Don't derive `Copy` on types larger than 16 bytes.

- Allocate large buffers directly on the heap, and reuse them in place.

  `Box::new(value)` builds `value` on the stack first and then moves it into the box, which can overflow the stack for large structs. Build large buffers straight on the heap with `vec![...].into_boxed_slice()`, and reset them with a `&mut self` method instead of building a new struct. The contents of a `Box` don't move when the `Box` moves, which gives you **pointer stability** for free.

  **Prefer:**

  ```rust
  struct Journal {
      headers: Box<[Header]>,
      buffer: Box<[u8]>,
  }

  impl Journal {
      fn new(header_count: usize, buffer_size: usize) -> Journal {
          Journal {
              headers: vec![Header::EMPTY; header_count].into_boxed_slice(),
              buffer: vec![0; buffer_size].into_boxed_slice(),
          }
      }

      fn reset(&mut self) {
          self.headers.fill(Header::EMPTY);
          self.buffer.fill(0);
      }
  }
  ```

  **Over:**

  ```rust
  struct Journal {
      headers: [Header; 65_536],
      buffer: [u8; 1 << 24],
  }

  fn main() {
      // Built on the stack, then moved into the box. Can overflow the stack.
      let journal = Box::new(Journal {
          headers: [Header::EMPTY; 65_536],
          buffer: [0; 1 << 24],
      });
  }
  ```

- **Shrink the scope** to minimize the number of variables at play and reduce the probability that the wrong variable is used.

- Calculate or check variables close to where/when they are used. **Don't introduce variables before they are needed.** Don't leave them around where they are not. This will reduce the probability of a POCPOU (place-of-check to place-of-use), a distant cousin to the infamous [TOCTOU](https://en.wikipedia.org/wiki/Time-of-check_to_time-of-use). Most bugs come down to a semantic gap, caused by a gap in time or space, because it's harder to check code that's not contained along those dimensions.

- Use simpler function signatures and return types to reduce dimensionality at the call site, the number of branches that need to be handled at the call site, because this dimensionality can also be viral, propagating through the call chain. For example, as a return type, `()` trumps `bool`, `bool` trumps `u64`, `u64` trumps `Option<u64>`, and `Option<u64>` trumps `Result<u64, E>`.

- Ensure that functions run to completion without suspending, so that precondition assertions are true throughout the lifetime of the function. In Rust, every `.await` is a suspension point where other code can run and change the world. Don't rely on an assertion made before an `.await` after it. Keep core logic synchronous where you can, and push `async` to the edges of the program.

- Be on your guard for **[buffer bleeds](https://en.wikipedia.org/wiki/Heartbleed)**. This is a buffer underflow, the opposite of a buffer overflow, where a buffer is not fully utilized, with padding not zeroed correctly. This may not only leak sensitive information, but may break deterministic behavior. Safe Rust zero-initializes memory, so the risk lives where you step outside it: `MaybeUninit`, `Vec::set_len`, reusing a buffer without clearing its tail, and writing `#[repr(C)]` structs to disk or the network as raw bytes, padding included.

- Use newlines to **group resource acquisition and release**. Rust releases resources automatically when a value goes out of scope (`Drop`), which makes the release point invisible. Where the order of release matters, call `drop(value)` explicitly, and keep it visually grouped with where the resource was acquired, to make leaks and ordering bugs easier to spot.

### Off-By-One Errors

- **The usual suspects for off-by-one errors are casual interactions between an `index`, a `count` or a `size`.** These are all primitive integer types, but should be seen as distinct types, with clear rules to cast between them. To go from an `index` to a `count` you need to add one, since indexes are _0-based_ but counts are _1-based_. To go from a `count` to a `size` you need to multiply by the unit. Again, this is why including units and qualifiers in variable names is important. Where the mix-ups are frequent, make them distinct types with newtypes.

- Show your intent with respect to division. For example, use `div_ceil()`, `div_euclid()` or `checked_div()`, and `assert!(a % b == 0)` before a division that must be exact, to show the reader you've thought through all the interesting scenarios where rounding may be involved.

### Testing

- **Tests must test exhaustively**, not only with valid data but also with invalid data, and as valid data becomes invalid. The boundary between the two is where the interesting bugs are.
- **Test the error paths.** Error-handling code rarely runs in production, which is why it is where catastrophic failures hide.
- **Tests exist to make change safe.** Without a good test suite, people avoid improving the design. With one, refactoring is routine.
- **Tests verify a design, they don't produce one.** Writing tests one at a time and coding just enough to pass each is tactical programming. Design the abstraction first, then test it.
- **Fix bugs test-first.** Before fixing a bug, write a test that fails because of it, then fix it and watch the test pass. Otherwise you don't know the fix worked.
- **Use deterministic simulation and fuzzing as the final line of defense,** behind a precise mental model and assertions.
- **Describe each test's goal and method at the top**, so readers can follow it or skip it.

### Style By The Numbers

- Run `cargo fmt` and `cargo clippy`.

- Use 4 spaces of indentation, rather than 2 spaces, as that is more obvious to the eye at a distance. This is `rustfmt`'s default.

- Hard limit all line lengths, without exception, to at most 100 columns for a good typographic "measure". Use it up. Never go beyond. Nothing should be hidden by a horizontal scrollbar. Let your editor help you by setting a column ruler. `rustfmt` uses 100 columns by default and wraps long signatures, calls and data structures for you.

  Similar to function length, the motivation behind the number 100 is physical: just enough to fit two copies of the code side-by-side on a screen.

- Pin the toolchain with a `rust-toolchain.toml` and set the `edition` and `rust-version` in `Cargo.toml`, so that every build, on every machine, uses the same compiler and the same lints.

### Dependencies

The policy is **“minimal dependencies”**. Dependencies, in general, inevitably lead to supply chain attacks, safety and performance risk, and slow compile times. For foundational infrastructure in particular, the cost of any dependency is further amplified throughout the rest of the stack.

Rust's standard library leaves out things like random numbers, serialization and argument parsing, so “zero” is often not practical. Reach for the standard library first. Every dependency must justify its weight, including everything it pulls in. Commit `Cargo.lock`, audit the tree with `cargo tree` and `cargo deny`, and prefer one well-understood crate over several convenient ones.

### Tooling

Similarly, tools have costs. A small standardized toolbox is simpler to operate than an array of specialized instruments each with a dedicated manual. The primary tool is Rust. It may not be the best for everything, but it's good enough for most things. Investing in Rust tooling makes it possible to tackle new problems quickly, with a minimum of accidental complexity in the local development environment.

> “The right tool for the job is often the tool you are already using—adding new tools has a higher cost than many people appreciate” — John Carmack

For example, the next time you write a script, instead of `scripts/*.sh`, write it in Rust using the [`cargo xtask`](https://github.com/matklad/cargo-xtask) pattern.

This not only makes your script cross-platform and portable, but introduces type safety and increases the probability that running your script will succeed on every machine, instead of hitting a Bash/Shell/OS-specific issue.

Standardizing on Rust for tooling reduces dimensionality: one language, one toolchain and one set of habits across every project, however many there are. This may be slower in the short term, but makes for more velocity in the long term.

---

## Review Checklist

### Design principles

1. Complexity is incremental: sweat the small stuff.
2. Working code isn't enough.
3. Make continual small investments to improve system design.
4. Modules should be deep.
5. Design interfaces so the most common usage is as simple as possible.
6. A simple interface matters more than a simple implementation.
7. General-purpose modules are deeper.
8. Separate general-purpose and special-purpose code.
9. Different layers should have different abstractions.
10. Pull complexity downward.
11. Define errors (and special cases) out of existence.
12. Design it twice.
13. Comments should describe things that aren't obvious from the code.
14. Design software for ease of reading, not ease of writing.
15. The increments of software development should be abstractions, not features.

### Red flags

If you see any of these, stop and look for a better design.

| Red flag | Symptom |
| --- | --- |
| Shallow module | The interface isn't much simpler than the implementation. |
| Information leakage | One design decision is reflected in several modules. |
| Temporal decomposition | Code is structured by execution order, not by what knowledge it hides. |
| Overexposure | Using a common feature forces you to learn about rare ones. |
| Pass-through method | A function only forwards its arguments to one with a similar signature. |
| Repetition | Nontrivial code appears again and again. |
| Special-general mixture | Special-purpose code is tangled with a general-purpose mechanism. |
| Conjoined methods | You can't understand one piece of code without reading another. |
| Comment repeats code | Everything in the comment is obvious from the code beside it. |
| Implementation contaminates interface | Interface docs describe details users don't need. |
| Vague name | A name could refer to many different things. |
| Hard to pick name | No precise, intuitive name comes to mind. |
| Hard to describe | Complete documentation for a variable or function has to be long. |
| Nonobvious code | The meaning or behaviour can't be understood with a quick read. |

### Hard rules

- [ ] No recursion. Every loop and queue has a fixed upper bound.
- [ ] At least two assertions per function on average. `assert!`, not `debug_assert!`. `panic = "abort"`.
- [ ] No function longer than 70 lines. No line longer than 100 columns.
- [ ] No `as` numeric casts. `overflow-checks = true` in release.
- [ ] No `unwrap()`. No `_ =>` wildcard on enums you own.
- [ ] No `unsafe` outside its one module, and every block has a `// SAFETY:` comment.
- [ ] No allocation after startup on hot paths.
- [ ] All warnings and lints at the strictest setting, denied in CI.
- [ ] Every type, field and function documented. Every error handled.
- [ ] Every dependency justified.

---

## The Last Stage

At the end of the day, keep trying things out, have fun, and remember—good software is not only fast, it's small!

Design is a fascinating puzzle: how can a problem be solved with the simplest possible structure? The reward for designing well is spending more of your time on that puzzle, and less of it chasing bugs through complicated, brittle code.

> “You don’t really suppose, do you, that all your adventures and escapes were managed by mere luck, just for your sole benefit? You are a very fine person, Mr. Baggins, and I am very fond of you; but you are only quite a little fellow in a wide world after all!”
>
> “Thank goodness!” said Bilbo laughing, and handed him the tobacco-jar.
