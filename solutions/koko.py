"""
LC 875 — Koko Eating Bananas
============================

Koko loves bananas. There are `len(piles)` piles, the i-th pile has `piles[i]` bananas.
The guards have left and will come back in `h` hours.

Koko decides her constant eating speed `k` (bananas per hour). Each hour, she chooses
ONE pile and eats `k` bananas from it. If the pile has fewer than `k` bananas, she eats
all of them and will not eat any more bananas during that hour (she does NOT roll the
leftover hour onto another pile).

Return the **minimum** integer speed `k` such that she can eat all the bananas within
`h` hours.

--------------------------------------------------------------------------------
Example 1:
    Input:  piles = [3,6,7,11], h = 8
    Output: 4

Example 2:
    Input:  piles = [30,11,23,4,20], h = 5
    Output: 30

Example 3:
    Input:  piles = [30,11,23,4,20], h = 6
    Output: 23

--------------------------------------------------------------------------------
Constraints:
    1 <= len(piles) <= 10^4
    len(piles) <= h <= 10^9
    1 <= piles[i] <= 10^9

--------------------------------------------------------------------------------
Recognition checklist — answer these THREE before writing a line:

    1. FINGERPRINT: why is this binary-search-on-the-answer? (3-part test:
       single-number answer? monotonic yes/no feasible(k)? big range?)

    2. BOUNDS [lo, hi]:  what is hi?  ... and watch the FLOOR:
         in ship_days, lo = max(weights) because a package can't be split.
         Here, CAN a pile be split across multiple hours? So what is lo, and
         is it the same kind of floor as the ship problem? (This is the trap.)

    3. feasible(k): hours Koko needs at speed k = sum over piles of (hours per pile).
         Hours to finish ONE pile of size p at speed k = ?  (integer-ceiling of p/k)
         Then: total_hours <= h ?

    Hint for the ceiling without floats:  ceil(p / k) == (p + k - 1) // k
                                          (or use math.ceil(p / k))
"""
from typing import List
import math

def feasible(piles: List[int], h: int, k: int) -> bool:
    """Given a fixed speed `k`, return True iff Koko finishes all piles within `h` hours."""
    # O(n) — sum the hours each pile costs at speed k, compare to h
    total = 0
    for p in piles:
        total = total + math.ceil(p/k)

    return total <= h


def minEatingSpeed(piles: List[int], h: int) -> int:
    # set lo, hi (the SPEED range), then binary-search the minimum feasible speed
    lo = 1
    hi = max(piles)

    while lo < hi:
        mid = (lo+hi)//2
        if feasible(piles,h,mid):
            hi = mid
        else:
            lo = mid + 1

    return lo



# ---- quick local checks ------------------------------------------------------
if __name__ == "__main__":
    assert minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    print("all passed")
