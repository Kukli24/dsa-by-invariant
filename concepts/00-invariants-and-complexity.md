# 0.1 — Invariants & Complexity (the lens)

This is the meta-skill that powers all classification. Master it and "which technique?" stops being a
guess.

---

## 1. Concept & invariant

### What is an invariant?
An **invariant** is a property that stays true *before and after every step* of your algorithm. It's
the promise your loop/recursion keeps. Good algorithms are "obviously correct" once you state the
invariant, because each step is just "preserve the invariant while making progress."

Three examples — notice each is a *sentence you can say out loud*:
- **Binary search:** "the answer, if it exists, is always inside `[lo, hi]`." Each step halves the range
  while preserving that → when the range is empty you have your answer.
- **Sliding window (longest valid):** "`[left, right]` is the longest *valid* window ending at `right`."
  Each step extends `right`, then shrinks `left` until valid again.
- **Kadane:** "`best` = the maximum subarray sum that *ends exactly at* the current index." Each step
  decides: extend the previous best, or start fresh here.

### Why invariant-thinking beats keyword-matching
Keywords describe the *surface*; invariants describe the *mechanism*. "Maximum contiguous subarray"
sounds like a window — but a window needs the invariant *"if the window is invalid, moving `left` fixes
it."* With negatives, that invariant is false, so the window is the wrong tool and it's actually DP.
**The keyword fooled you; the invariant wouldn't have.**

> **The habit to build:** before coding, finish the sentence *"At every step my method maintains that
> ______, while making progress toward ______."* If you can't, you've misclassified — stop and rethink.

### Progress + invariant = correctness
Every loop/recursion needs two things: an **invariant** (what's preserved) and a **measure of progress**
(what strictly shrinks toward a base case — range size, index, remaining items). Termination bugs and
infinite loops are almost always a broken progress measure.

---

## 2. Complexity reasoning (the cost model)

### Count operations as a function of input size
- Drop constants and lower-order terms: 3n² + 5n → O(n²).
- **Nested independent loops multiply** (two loops over n → n²); **sequential loops add** (n + n → n).
- A loop that **halves** the problem each step → O(log n). Halving and doing O(n) work per level → O(n log n).
- Recursion: total cost = (work per call) × (number of calls). Draw the recursion tree.
- **Space** = peak memory: data structures + recursion depth (call stack). Balanced tree depth O(log n),
  skewed/linear recursion O(n).

### The amortized idea
A single op may occasionally be expensive but *averaged* over many ops it's cheap. Python `list.append`
is O(1) *amortized* (occasional O(n) resize, rare enough to average out). Hash ops are O(1) *average*,
O(n) worst-case on collisions.

### Recite these
| Structure | Search | Insert | Delete | Note |
|---|---|---|---|---|
| list | O(n) | O(1)* append / O(n) middle | O(n) | `*`amortized; `pop()` end O(1) |
| dict/set | O(1) avg | O(1) avg | O(1) avg | worst O(n) |
| deque | O(n) | O(1) ends | O(1) ends | BFS queue |
| heap | O(n) | O(log n) | O(log n) pop-min | min-heap; negate for max |
| balanced BST | O(log n) | O(log n) | O(log n) | sorted order, range queries |

Sorting (Timsort `sorted()`): **O(n log n)**, stable. Merge sort O(n log n)/O(n) space. Quicksort
O(n log n) avg, O(n²) worst.

---

## 3. Constraint reverse-engineering (turn limits into a plan)

Before solving, read the constraints and **work backward** to the allowed complexity — it prunes
techniques for free. Target ≈ 10⁸ operations per second.

| Constraint | Allowed time | Points toward |
|---|---|---|
| n ≤ 10–12 | O(n!) | permutations / brute ordering |
| n ≤ 20–22 | O(2ⁿ) | subsets, **bitmask DP**, meet-in-the-middle |
| n ≤ 500 | O(n³) | interval/matrix DP, Floyd-Warshall |
| n ≤ 5,000 | O(n²) | pairwise DP, grid DP |
| n ≤ 10⁵–10⁶ | O(n log n)/O(n) | sort, heap, window, binary search, hashing |
| n ≤ 10⁸ | O(n)/O(log n) | single pass, math, prefix sums |
| answer = a number, range ≤ 10⁹, **"min/max X s.t. P(X)"** | O(log range) | **binary search on the answer** |

**Worked example of the reasoning:** "Array of 10⁵ ints, find if two sum to target." 10⁵ → need
≤ O(n log n). Brute force O(n²) = 10¹⁰ → too slow. So: sort + two pointers (n log n), or hash set (n).
The constraint *decided* the approach before you thought hard.

---

## 4. Practice (do these on a blank page, out loud)

**A — State the invariant** for each (no code, just the sentence):
1. Reversing a linked list iteratively.
2. Merging two sorted arrays.
3. The classic "remove duplicates from a sorted array in place."

**B — Reverse-engineer the technique** from constraints alone (don't solve):
1. n ≤ 18, "minimum cost to visit all cities." → ?
2. n ≤ 10⁵, "longest subarray with sum ≤ k, all positive." → ?
3. "Ship packages within D days; find the least ship capacity," weights up to 10⁹ total. → ?
4. n ≤ 400, "min cost to merge stones." → ?

**C — Spot the broken invariant:** Why does a sliding window fail for "max-sum subarray with negatives,"
but work for "longest subarray with at most k distinct characters"? Say it in one sentence each.

---

## 5. Self-check
- [ ] Define "invariant" and state a correct one for binary search, sliding window, and Kadane.
- [ ] Given 5 constraint specs, name the target complexity + a candidate technique in <60s each.
- [ ] Explain *why* a window fails on max-subarray-with-negatives using the invariant (not keywords).
