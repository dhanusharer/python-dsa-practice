"""Subarray Sum Equals K.

Count the total number of contiguous subarrays whose sum equals k.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from collections import defaultdict
from typing import List


def subarray_sum(nums: List[int], k: int) -> int:
    prefix_counts = defaultdict(int)
    prefix_counts[0] = 1
    running = 0
    count = 0

    for num in nums:
        running += num
        count += prefix_counts[running - k]
        prefix_counts[running] += 1
    return count


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2
    assert subarray_sum([1, -1, 0], 0) == 3
    print("Subarray sum equals K passed.")
