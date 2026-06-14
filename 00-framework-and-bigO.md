# Framework, Big-O & Pattern Triggers — review before every session

## The 7-step problem-attack loop (drill until automatic)
1. **Clarify & restate** — repeat the problem back. Ask: input size/ranges, types, duplicates,
   empty/negative/single element, sorted?, return format, in-place vs new. Confirm assumptions aloud.
2. **Examples & edge cases** — write 1–2 concrete examples incl. one nasty edge case.
3. **Brute force first** — state the naive idea + its time/space. Then say "now let's optimize."
4. **Identify the pattern / bottleneck** — what repeated work is brute force doing? Map bottleneck →
   the data structure that kills it. Name the pattern out loud.
5. **Plan before coding** — approach in plain English, name the data structures + the **invariant**.
   Get interviewer buy-in before typing.
6. **Code cleanly, narrating** — meaningful names, talk while you type.
7. **Trace & test** — dry-run on examples + an edge case, fix bugs, state final **time & space**.

Time budget in 45 min: ~5–8 min steps 1–5, ~25 min code, ~7–10 min test. Never go silent.

### Tips for hard problems
- Solve a **smaller version by hand** and watch your own process — the algorithm hides there.
- **Reduce to a known pattern:** "what's the simplest sub-problem I can already solve?" then generalize.
- **Name the bottleneck, pick the tool:** lookup→hash; repeated min/max→heap; order/pairs→sort+two
  pointers; next greater/smaller→monotonic stack; range sums→prefix sums; shortest unweighted→BFS;
  try all choices→backtracking; overlapping subproblems→DP.
- **Draw it.** Think in **invariants** — what does each step preserve?
- **Stuck?** Say what you're weighing out loud; using a hint well scores better than silence.

---

## Big-O cheat sheet

### Growth (best → worst), n = input size
`O(1) < O(log n) < O(n) < O(n log n) < O(n^2) < O(2^n) < O(n!)`
- Rough ceiling per round: O(n log n) or better is "good"; O(n^2) only if n is small.
- n ≤ ~20 → exponential/backtracking is often fine. n ≤ ~10^3 → O(n^2) ok. n ≥ ~10^5 → need O(n log n)/O(n).

### Common Python structure costs
| Structure | Access | Search | Insert | Delete | Notes |
|---|---|---|---|---|---|
| list (dynamic array) | O(1) | O(n) | O(1) amortized append / O(n) middle | O(n) | `pop()` end O(1) |
| dict / set (hash) | — | O(1) avg | O(1) avg | O(1) avg | worst O(n) on collisions |
| deque (collections) | O(1) ends | O(n) | O(1) ends | O(1) ends | use for BFS queue |
| heapq (binary heap) | min O(1) | O(n) | O(log n) | O(log n) pop | min-heap; negate for max |
| str | O(1) | O(n) | immutable | immutable | building → join a list |

### Sorting / recursion facts to recite
- Merge sort: **O(n log n)** time, O(n) space, stable. Quick sort: **O(n log n)** avg, O(n^2) worst.
- Python `sort()`/`sorted()` = Timsort, **O(n log n)**, stable.
- Recursion space = O(depth of call stack). Balanced tree depth O(log n); skewed O(n).

---

## Pattern → trigger cheat sheet
| Signal in the prompt | Likely pattern |
|---|---|
| pair/triplet summing to target, sorted array, in-place | Two Pointers |
| longest/smallest substring/subarray with property X | Sliding Window |
| count / lookup / seen-before / anagrams / frequency | Hash Map / Set |
| next greater/smaller, matching parens, monotonic | Stack / Monotonic Stack |
| sorted + find/threshold, "min capacity/speed such that…" | Binary Search (incl. on answer) |
| top-K, k closest/largest, streaming median, merge-k | Heap / Priority Queue |
| grid/islands/connected, shortest unweighted path, prerequisites | Graph BFS/DFS / Topo / Union-Find |
| all subsets/permutations/combinations, word search | Backtracking |
| number of ways, min/max cost, overlapping subproblems | Dynamic Programming |
| overlapping/merge/insert ranges, meeting rooms | Intervals (sort by start/end) |

---

## Google-Doc survival checklist (no compiler!)
- [ ] Re-read code line by line; trace one example by hand before declaring done.
- [ ] Watch: off-by-one, `range` bounds, mutable default args (`def f(x, seen=set())` ← bug),
      integer `//` vs float `/`, shallow copy vs deep copy, modifying a list while iterating.
- [ ] State final time & space complexity out loud.
- [ ] Have 2–3 questions ready for the interviewer.
