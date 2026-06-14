# Pattern Recognition — the classification engine

How to look at a cold problem and name the technique with confidence. **Classify by invariant, not by
keyword.** Surface words lie; the structure of the problem doesn't.

---

## The 5-step classification routine (run this every time)
1. **Extract the signals** — input type & shape, what's *returned* (a value? a count? all of them? a
   boolean? the best one?), constraints/ranges, and any structure (sorted? a tree? a grid? a DAG?).
2. **Reverse-engineer the target complexity from the constraints** (table below). This *alone* often
   cuts the candidate set in half before you've thought about the problem.
3. **Map signals → candidate techniques** (signal table below).
4. **Disambiguate with confusion pairs** — when two candidates both fit, ask the *discriminating
   question* (the section that follows). This is where most people misclassify.
5. **Confirm via the invariant** — state the property each step preserves. If you can't name an
   invariant for your chosen technique on *this* problem, you've probably picked wrong.

---

## Step 2 — Constraints → complexity → technique
The single most underused signal. Work backward from the biggest `n` that must run in ~1 second (~10^8 ops).

| Constraint | Target time | Strongly implies |
|---|---|---|
| n ≤ 10–12 | O(n!) | permutations / brute force ordering |
| n ≤ 20–22 | O(2ⁿ) | subsets, **bitmask DP**, meet-in-the-middle |
| n ≤ 100–500 | O(n³) | Floyd-Warshall, interval/matrix DP, triple loops |
| n ≤ 2,000–5,000 | O(n²) | pairwise DP, 2D grid DP, n² two-pointer |
| n ≤ 10⁵–10⁶ | O(n log n) / O(n) | sort+scan, heap, sliding window, binary search, hashing |
| n ≤ 10⁷–10⁸ | O(n) tight / O(log n) | single pass, math, prefix sums |
| **answer is one number, range up to 10⁹, "min/max X such that P(X)"** | **O(log(range))** | **binary search on the answer** |
| huge n but only "does X exist / count" | O(1)/O(log n) | math, formula, pigeonhole |

> Memorize the phrasing:
> **"smallest/largest value such that a condition holds" + a monotonic condition = binary search on the answer.**

---

## Step 3 — Signal → candidate technique
| Signal in the prompt | Candidate technique(s) |
|---|---|
| "have I seen X", count, frequency, anagram, dedupe, complement | Hash map / set |
| pair/triplet to a target **in a sorted array**, partition in place, both ends | Two pointers |
| **longest/shortest contiguous** subarray/substring with a property | Sliding window |
| range-sum / sub-array-sum queries, "sum between i..j" | Prefix sums (+ hash for subarray-sum-equals-k) |
| next greater/smaller, spans, "remove to make monotonic", nesting/parens | Stack / monotonic stack |
| sorted data + find/threshold, OR "min X such that…" (monotonic) | Binary search (on array / on answer) |
| top-K, k-th largest/smallest, repeatedly pull min/max, streaming median, merge-k | Heap (or quickselect, or bucket) |
| hierarchical, paths/depth, ancestor, BST order | Tree DFS/BFS |
| grid/islands, connectivity, shortest **unweighted** path, levels | Graph BFS/DFS / flood fill |
| ordering with prerequisites, "is it possible to schedule", DAG | Topological sort (Kahn's / DFS) + cycle check |
| dynamic connectivity, "are these in the same group", # components | Union-Find |
| weighted shortest path, "min cost to reach" | Dijkstra (0/1 weights → 0/1 BFS) |
| **enumerate all** subsets/combinations/permutations, build-a-valid-config | Backtracking |
| count ways / min-max cost, "can you reach", overlapping subproblems + choices | Dynamic programming |
| local-optimal-seems-to-work, sort-then-pick, intervals | Greedy (must justify!) |
| overlapping/merge ranges, meeting rooms, "max simultaneous" | Intervals (sort + sweep) |

---

## Step 4 — Confusion pairs (the part that separates mid from strong)
When two candidates fit, this is the discriminating question to ask.

### Sliding Window  vs  Two Pointers
- Both walk pointers across an array. **Sliding window** keeps a *contiguous range* and asks about a
  property *of that range* (length/sum/distinct-count). **Two pointers** (opposite ends) exploits
  **sortedness** to discard half the search space per step.
- **Discriminator:** "Is the array sorted and am I converging from both ends?" → two pointers.
  "Am I tracking a property of a contiguous window that grows/shrinks?" → sliding window.

### Sliding Window  vs  DP / Kadane
- A sliding window **requires a monotonic shrink condition**: when the window violates the constraint,
  moving `left` *must* make progress toward valid. This holds for "no repeats", "sum ≤ k with positives",
  "at most k distinct".
- **It breaks with negative numbers / no constraint to violate.** "Max-sum subarray with negatives" has
  no shrink rule (adding elements can help or hurt) → it's **DP (Kadane)**: *best ending at i = max(a[i],
  a[i] + best ending at i-1)*.
- **Discriminator:** "If my window goes bad, does moving `left` reliably fix it?" Yes → window. No, or
  the 'bad' state isn't well-defined → DP.

### Greedy  vs  DP
- Both optimize. **Greedy** commits to the locally-best choice and never reconsiders — only correct if
  an *exchange argument* proves a local optimum is globally safe. **DP** keeps all promising partial
  states because a locally-worse choice may win later.
- **Discriminator:** "Can a choice that looks worse now lead to a better total?" Yes → DP. "Can I prove
  greedy never regrets?" → greedy. When unsure in an interview, **default to DP** (correct but slower
  beats fast-but-wrong), then optimize to greedy if you can justify it.

### Backtracking  vs  DP
- **Backtracking** enumerates/constructs *actual* solutions (you need to *output* the subsets/paths).
  **DP** *counts* or finds the *optimal value* over overlapping subproblems (you need a number, not the
  configs).
- **Discriminator:** "Do I need to return the things themselves, or just how many / the best value?"
  Things → backtracking. A count/optimum with reusable subproblems → DP. (If you're backtracking and
  the *same subproblem recurs*, that's DP/memoization knocking.)

### BFS  vs  DFS
- **BFS** = shortest path / fewest steps in an **unweighted** graph, level-by-level. **DFS** = explore
  fully, good for connectivity, cycle detection, topological order, "any path / all paths", tree recursion.
- **Discriminator:** "Do I need the *shortest/min number of steps*?" → BFS. Otherwise DFS is usually simpler.

### Binary search on array  vs  on the answer
- **On array:** the data is sorted; you search for a value/boundary in it.
- **On the answer:** the data may be unsorted; you binary-search the *space of possible answers* because
  there's a **monotonic predicate** `P(x)` — once true it stays true (e.g. "can we finish in ≤ x time?").
- **Discriminator:** "Is there a value x where the feasibility flips from No→Yes exactly once?" → search the answer.

### Subsets vs Combinations vs Permutations
- **Subsets:** every element is *in or out* → 2ⁿ. Decision tree of include/exclude.
- **Combinations** (choose k, order irrelevant): like subsets but stop at size k; advance a `start`
  index so you never reuse earlier elements → no duplicate orderings.
- **Permutations** (order matters): n! ; track a `used[]` set, every unused element is a choice at each step.
- **Discriminator:** "Does order matter?" Yes → permutations. "Fixed size, order irrelevant?" → combinations.
  "All possible groupings?" → subsets.

### Topological sort: Kahn's vs DFS
- **Kahn's (BFS):** compute in-degrees, start from in-degree-0 nodes, peel them off, decrement
  neighbors. **If you can't peel all nodes, there's a cycle** (→ "impossible").
- **DFS:** post-order gives reverse topo order; detect a cycle via a "currently-in-recursion-stack" mark.
- Both are valid; **cycle detection is the real deliverable** for "can this be scheduled?" — don't hand-wave it.

### Heap vs Sort vs Bucket (top-K shape)
- **Sort everything:** O(n log n), simplest, fine when n is modest.
- **Min-heap of size k:** O(n log k) — best when k ≪ n or it's a stream.
- **Bucket sort by frequency / quickselect:** O(n) — when keys are counts/bounded.
- **Discriminator:** streaming or k≪n → heap; need exact O(n) and values are bounded counts → bucket.

---

## Step 5 — The invariant test
Before you code, finish this sentence: *"At every step, my method maintains that ______."*
Examples: two pointers → *"all pairs outside [l,r] are already ruled out."* Sliding window → *"[l,r]
is the longest valid window ending at r."* Binary search → *"the answer lies in [lo,hi]."* DP → *"dp[i]
is the optimum for the subproblem ending at i."* If you can't fill the blank, stop — you've misclassified.
