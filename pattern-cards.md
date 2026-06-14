# Pattern Cards — a pre-interview review deck

One card per pattern: **trigger → template → gotchas → complexity**. Cards marked _(to be filled)_ are
placeholders to be written as each topic is covered.

---

## 1. Hash Map / Set
**Trigger:** need fast lookup of "have I seen X?", counting frequencies, complement search, grouping,
de-duplication. Turns an O(n) inner search into O(1).

**Template — complement lookup (Two Sum shape):**
```python
def two_sum(nums, target):
    seen = {}                      # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:     # O(1) lookup
            return [seen[target - x], i]
        seen[x] = i
    return []
```
**Template — frequency count:**
```python
from collections import Counter, defaultdict
count = Counter(nums)              # {value: occurrences}
groups = defaultdict(list)         # key -> list, no KeyError
```
**Gotchas:** insert *after* checking (don't match an element with itself); `defaultdict` to avoid
KeyError; tuple/frozenset as keys must be hashable (lists aren't).
**Complexity:** time O(n), space O(n).

---

## 2. Two Pointers _(to be filled)_
**Trigger:** sorted array, find pair/triplet, partition in place, compare from both ends.

---

## 3. Sliding Window _(to be filled)_
**Trigger:** longest/shortest contiguous subarray/substring satisfying a constraint.

---

## 4. Stack / Monotonic Stack _(to be filled)_
**Trigger:** matching/nesting (parens), "next greater/smaller element", undo, parsing.

---

## 5. Binary Search — incl. SEARCH ON THE ANSWER
**Trigger — plain binary search:** find a value *inside* a sorted array.
**Trigger — search on the answer (the powerful one):** ALL THREE must hold —
  1. **answer is a single number** (a speed, a capacity, a cap, a length, a time);
  2. **`feasible(x)` is a yes/no** check that lets you **discard a whole half** of the candidate range;
  3. **the candidate range is large** (so halving it = big win).
No search keyword in the prompt — it's disguised as logistics/partitioning ("min eating speed",
"least ship capacity", "split array minimizing the largest sum"). Classify by the 3 properties, not words.

**Template — minimize-X (leftmost True):**
```python
def solve(...):
    lo, hi = <smallest possible answer>, <largest possible answer>
    while lo < hi:                 # NOT <= ; loop ends with lo == hi
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid               # mid works, but maybe smaller does too — KEEP it
        else:
            lo = mid + 1           # mid fails — discard it AND everything below
    return lo                      # first True
```
`feasible` goes `False…False│True…True` as x grows → you return the boundary.

**Setting bounds — the trap that separates mastery from template-copying:**
`lo` is often a **correctness guard on `feasible`, not just a tight bound.**
  - **`lo = max(items)`** when an item **can't be split** (ship LC1011, split-array LC410): feasible's
    greedy *assumes* one item fits the budget; a smaller `lo` makes feasible LIE.
  - **`lo = 1`** ONLY when an item **can** be split across steps (Koko LC875: a pile eaten over hours).
  Ask: "can one element overflow a single bucket?" Yes → ship-style floor. No → 1 is safe.

**Gotchas:** `while lo < hi` + `hi = mid` + `return lo` (mixing in `<=` or `hi = mid-1` → infinite loop /
off-by-one); float-free ceiling `(p+k-1)//k`; verify monotonicity direction before picking minimize vs maximize.
**Complexity:** always say it as **O(check) × O(steps)** = `O(feasible) × O(log range)`.
**Canonical problems:** Koko LC875, Split Array Largest Sum LC410, Ship Capacity LC1011. Deep notes:
`concepts/02-binary-search-on-answer.md`.

---

## 6. Linked List _(to be filled)_
**Trigger:** in-place reversal, cycle detection, fast/slow pointers, merge.

---

## 7. Trees (DFS / BFS) _(to be filled)_
**Trigger:** hierarchical data, traversals, path/depth questions, BST properties.

---

## 8. Heap / Priority Queue _(to be filled)_
**Trigger:** top-K, k-th largest/smallest, repeatedly pull min/max, streaming median.

---

## 9. Backtracking _(to be filled)_
**Trigger:** enumerate all subsets/permutations/combinations, constraint search, word search.

---

## 10. Graphs (BFS/DFS/Topo/Union-Find) _(to be filled)_
**Trigger:** grids/islands, connectivity, shortest unweighted path, prerequisites/ordering.

---

## 11. Dynamic Programming _(to be filled)_
**Trigger:** count ways / min-max cost with overlapping subproblems & optimal substructure.

---

## 12. Intervals _(to be filled)_
**Trigger:** overlapping ranges, merge/insert, meeting rooms. Usually sort by start (or end) first.
