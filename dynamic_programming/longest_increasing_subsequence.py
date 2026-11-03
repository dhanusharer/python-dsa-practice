"""Longest Increasing Subsequence (LIS).

Compute the length of the strictly increasing subsequence using patience sorting
with binary search.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

import bisect
from typing import List


def length_of_lis(nums: List[int]) -> int:
    tails: List[int] = []
    for num in nums:
        idx = bisect.bisect_left(tails, num)
        if idx == len(tails):
            tails.append(num)
        else:
            tails[idx] = num
    return len(tails)


if __name__ == "__main__":
    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
    assert length_of_lis([7, 7, 7, 7]) == 1
    print("Longest increasing subsequence passed.")
