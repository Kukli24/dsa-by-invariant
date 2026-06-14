"""
LC 410 — Split Array Largest Sum
================================

Given an integer array `nums` and an integer `k`, split `nums` into `k`
non-empty CONTIGUOUS subarrays.

Minimize the LARGEST sum among those `k` subarrays, and return that minimized
largest sum.

--------------------------------------------------------------------------------
Example 1:
    Input:  nums = [7,2,5,10,8], k = 2
    Output: 18
    Explanation: best split is [7,2,5] | [10,8] -> sums 14 and 18; largest = 18.

Example 2:
    Input:  nums = [1,2,3,4,5], k = 2
    Output: 9
    Explanation: [1,2,3] | [4,5] -> sums 6 and 9; largest = 9.

Example 3:
    Input:  nums = [1,4,4], k = 3
    Output: 4

--------------------------------------------------------------------------------
Constraints:
    1 <= len(nums) <= 1000
    0 <= nums[i] <= 10^6
    1 <= k <= min(50, len(nums))

--------------------------------------------------------------------------------
Recognition checklist — answer these THREE before writing a line:

    1. FINGERPRINT: why is this binary-search-on-the-answer? What single number
       are we searching for? (Hint: we're NOT searching for a split — we're
       searching for the *cap* on the largest sum, then asking if k splits suffice.)

    2. BOUNDS [lo, hi]:  here `feasible(cap)` will GREEDILY pack contiguous
       elements into a subarray until adding the next one would exceed `cap`,
       then start a new subarray. Counting how many subarrays that takes.
         - What is hi? (the cap so generous everything fits in ONE subarray.)
         - And watch the FLOOR again. In Koko, lo = 1 because a pile could be
           SPLIT across hours. Here, can a single element be split across two
           subarrays? It cannot. So what must lo be — and is this the SAME kind
           of floor as Koko, or the OPPOSITE (ship-style)?  (This is the point
           of this problem.)

    3. feasible(cap): greedily walk nums, summing into the current subarray;
       when the running sum would exceed `cap`, close the subarray (count++)
       and start a new one with the current element. Return: does the number
       of subarrays needed come out <= k?
         - Direction check: a BIGGER cap needs FEWER subarrays. So feasible is
           False...False | True...True as cap grows. You want the FIRST True
           (the minimum cap). Which way do lo/hi move?
"""
from typing import List


def feasible(nums: List[int], k: int, cap: int) -> bool:
    """True iff nums can be split into <= k contiguous subarrays each with sum <= cap."""
    # O(n) greedy — count subarrays needed when no subarray may exceed `cap`
    arrays = 1
    total = 0
    for x in nums:
        total = total + x
        if total > cap:
            arrays += 1
            total = x
    return arrays <= k



def splitArray(nums: List[int], k: int) -> int:
    # set lo, hi (the CAP range), then binary-search the minimum feasible cap
    lo = max(nums)
    hi = sum(nums)

    while lo < hi:
        mid = (lo+hi)//2
        if feasible(nums,k,mid):
            hi = mid
        else:
            lo = mid+1

    return lo

# ---- quick local checks ------------------------------------------------------
if __name__ == "__main__":
    assert splitArray([7, 2, 5, 10, 8], 2) == 18
    assert splitArray([1, 2, 3, 4, 5], 2) == 9
    assert splitArray([1, 4, 4], 3) == 4
    print("all passed")
