# DS&A by Invariant

A reference for making medium/hard algorithm problems **routine** through deep understanding rather
than memorization — re-deriving the right technique in seconds because you understand the machinery
underneath, not because you recognized the problem.

## Philosophy

Memorized solutions have shallow roots; they break on anything novel. This reference trains four layers:

1. **Data structures from first principles** — for each: its *invariant*, what it makes cheap and why;
   build it from scratch once.
2. **Techniques as redundancy-killers** — each technique eliminates specific repeated work; learn
   *what redundancy* and *what invariant* makes it safe.
3. **A classification engine** — detect the technique on a cold problem from signals, constraints, and
   confusion-pair disambiguation (see [`01-pattern-recognition.md`](01-pattern-recognition.md)).
4. **Deliberate practice** — spaced retrieval, interleaving, and an error log.

**Classify by invariant, not by keyword.** Surface keywords lie — "max contiguous subarray" isn't
always a sliding window — the invariant doesn't.

## Repository layout

- [`00-framework-and-bigO.md`](00-framework-and-bigO.md) — the 7-step attack loop + Big-O cheat sheet.
- [`01-pattern-recognition.md`](01-pattern-recognition.md) — the classification engine: decision tree,
  signals, confusion pairs, constraint reverse-engineering.
- [`concepts/`](concepts/) — one deep note per topic (the invariant, build-from-scratch, patterns).
- [`pattern-cards.md`](pattern-cards.md) — a condensed review deck.
- [`solutions/`](solutions/) — worked solutions, each narrating detection → plan → code → test.

## The golden rule

Narrate every solve: **Clarify → Brute force → Optimize (name the invariant) → Code → Test**, and
always state final **time & space**.

## License

[MIT](LICENSE)
