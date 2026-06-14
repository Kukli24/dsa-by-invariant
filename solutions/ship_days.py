"""
LC 1011 — Capacity To Ship Packages Within D Days
==================================================

A conveyor belt has packages that must be shipped from one port to another within
`days` days.

The i-th package on the belt has weight `weights[i]`. Each day, we load the ship
with packages on the belt **in the given order**. We may not load more weight than
the maximum weight capacity of the ship.

Return the **least** weight capacity of the ship that will result in all the packages
on the belt being shipped within `days` days.

--------------------------------------------------------------------------------
Example 1:
    Input:  weights = [1,2,3,4,5,6,7,8,9,10], days = 5
    Output: 15
    Explanation: A ship capacity of 15 is the minimum to ship all packages in 5 days:
        Day 1: 1, 2, 3, 4, 5
        Day 2: 6, 7
        Day 3: 8
        Day 4: 9
        Day 5: 10
    Note that packages cannot be split, and the order is fixed. A capacity of 14
    would force a 6th day, so 15 is the minimum.

Example 2:
    Input:  weights = [3,2,2,4,1,4], days = 3
    Output: 6

Example 3:
    Input:  weights = [1,2,3,1,1], days = 4
    Output: 3

--------------------------------------------------------------------------------
Constraints:
    1 <= days <= len(weights) <= 5 * 10^4
    1 <= weights[i] <= 500

--------------------------------------------------------------------------------
Recognition checklist (this IS the algorithm):
    1. Bounds: smallest capacity that could conceivably work  = ?   (vs a single package)
                trivially-always-works ceiling                = ?   (one day holds everything)
    2. feasible(cap): greedily walk weights, count days needed; days_needed <= days ?
    3. Loop: minimize-X template -> feasible(mid): hi = mid ; else lo = mid + 1 ; return lo
    4. Complexity in O(check) x O(steps) form.
"""
from typing import List


def feasible(weights: List[int], days: int, cap: int) -> bool:
    """Given a fixed capacity `cap`, return True iff all packages ship within `days`."""
    # greedy O(n) simulation — count days needed at this capacity
    days_needed = 1
    current_load = 0
    for w in weights:
        if current_load + w <= cap:
            current_load += w
        else:
            days_needed += 1
            current_load = w
    return days_needed <= days

def shipWithinDays(weights: List[int], days: int) -> int:
    # set lo, hi (the ANSWER range, not indices), then binary-search the boundary
    lo = max(weights)
    hi = sum(weights)

    while lo < hi:
        mid = (lo + hi) // 2
        if feasible(weights, days, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---- quick local checks ------------------------------------------------------
if __name__ == "__main__":
    assert shipWithinDays([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert shipWithinDays([3, 2, 2, 4, 1, 4], 3) == 6
    assert shipWithinDays([1, 2, 3, 1, 1], 4) == 3
    print("all passed")
