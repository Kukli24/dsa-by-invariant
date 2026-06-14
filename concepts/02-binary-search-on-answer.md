# 2.2 — Binary Search on the Answer (search the answer space, not the array)

One of the highest-leverage patterns: a whole class of "min/max" problems that *look* like greedy or DP
collapse to a logarithmic search once you see them.

---

## 1. The core idea

Ordinary binary search looks for a value **inside a sorted array**. Binary search on the answer looks for
the optimal **answer inside a range of candidate answers** — you never sort or even scan the inputs as the
search target. You ask a yes/no question about a candidate answer and use the *monotonicity of that answer*
to halve the candidate range.

You're searching an imaginary sorted array: `[is X=1 feasible?, X=2?, X=3?, …]` which looks like
`[No, No, …, No, Yes, Yes, …, Yes]`. Binary search finds the boundary.

---

## 2. The recognition fingerprint (burn this in)

All three must hold:
1. **The answer is a single number** (a capacity, a speed, a length, a time, a threshold).
2. **You can write a yes/no `feasible(X)`** check — "if the answer were exactly X, does the spec hold?"
3. **`feasible` is monotonic in X** — once it flips True it stays True (or vice-versa). Bigger budget →
   never harder.

If all three → **binary search the answer**, `O(check) × O(log range)`.

> **The trap:** the problem is usually disguised as a logistics / scheduling / partitioning *story* with
> **no search keyword at all** ("least ship capacity," "minimum eating speed," "split array into k parts
> minimizing the largest sum"). Classify by the three properties above, **not** by vocabulary.

Phrase-shaped tells: *"minimum X such that…", "maximum X such that…", "smallest/largest … so that it's
possible to…", "minimize the maximum / maximize the minimum."*

---

## 3. The template (leftmost-True — "minimize X")

```python
def solve(...):
    lo, hi = MIN_POSSIBLE_ANSWER, MAX_POSSIBLE_ANSWER   # the candidate range, NOT array indices
    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(mid):
            hi = mid          # mid works → answer is mid or smaller; keep mid in range
        else:
            lo = mid + 1      # mid too small → answer is strictly larger
    return lo                 # lo == hi == smallest feasible X

def feasible(X):
    # simulate the spec assuming the answer is X; return True/False
    ...
```

For **"maximize X"** (largest X that still works), mirror it: `if feasible(mid): lo = mid` else
`hi = mid - 1`, and use `mid = (lo + hi + 1) // 2` to avoid an infinite loop.

**Invariant** (say it out loud): *the answer always lies in `[lo, hi]`*; each step discards a half that
provably can't contain it. Progress measure: `hi - lo` strictly shrinks. (Same lens as Module 0.1.)

---

## 4. Setting the bounds

- `lo` = the smallest answer that could *conceivably* work (often `max(single element)` — e.g. ship
  capacity must be ≥ the heaviest package, or a partition's largest sum is ≥ its biggest element).
- `hi` = the trivially-always-feasible answer (often `sum(all)` — one day / one part holds everything).
- Getting `lo` right is where bugs hide: too low and `feasible` may be ill-defined.

---

## 5. Complexity — always `O(check) × O(steps)`

- steps = `O(log(hi - lo))` = log of the **value range**, not log n. For ranges ≤ 10⁹ that's ~30.
- check = whatever one `feasible(X)` costs — usually `O(n)` to scan/simulate.
- Total typically **`O(n log(range))`**. Never write a bare `O(log)` — the check is not free.

---

## 6. Canonical problems (same skeleton, different `feasible`)

| Problem | Answer X | `feasible(X)` |
|---|---|---|
| Capacity to ship within D days (LC 1011) | ship capacity | greedily fill days; days used ≤ D? |
| Koko eating bananas (LC 875) | bananas/hour | hours to finish ≤ H? |
| Split array largest sum (LC 410) | max allowed part-sum | #parts needed ≤ k? |
| Kth smallest in sorted matrix (LC 378) | a value | count(elements ≤ X) ≥ k? |
| Magnetic force / aggressive cows | min gap | can place all balls ≥ gap apart? |

Notice: every `feasible` is a **greedy simulation** that's easy *once X is fixed*. That's the magic —
fixing the answer turns a hard optimization into a trivial check.

---

## 7. Pitfalls
- Searching array indices instead of the **value/answer range**. (The whole point is the latter.)
- Wrong loop form for maximize vs minimize → infinite loop. Memorize both, including the `+1` in `mid`.
- `lo` set too low (forgetting the "≥ largest single element" floor).
- Forgetting monotonicity actually holds — *prove it in one sentence* before trusting the search.

---

## 8. Self-check
- [ ] State the 3-part fingerprint from memory and apply it to a disguised (no-keyword) problem.
- [ ] Write the minimize-X template from blank, bounds correct, and explain the invariant + progress.
- [ ] Solve 2 unseen answer-space problems clean, each with a one-sentence monotonicity justification
      and a correct `O(check) × O(steps)` complexity.
      Worked: LC 875 Koko (`solutions/koko.py`) and LC 410 Split Array Largest Sum
      (`solutions/split_array.py`). The bound↔check contract: `lo = max` is a correctness guard
      (ship / 410), `lo = 1` only when items are splittable (Koko).
