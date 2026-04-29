"""Split Array Largest Sum.

Split nums into k non-empty contiguous subarrays to minimize the largest
subarray sum.

Time Complexity: O(n log(sum(nums)))
Space Complexity: O(1)
"""

from typing import List


def split_array(nums: List[int], k: int) -> int:
    def can_split(max_sum: int) -> bool:
        parts = 1
        current = 0
        for num in nums:
            if current + num > max_sum:
                parts += 1
                current = num
            else:
                current += num
        return parts <= k

    left, right = max(nums), sum(nums)
    while left < right:
        mid = (left + right) // 2
        if can_split(mid):
            right = mid
        else:
            left = mid + 1
    return left


if __name__ == "__main__":
    assert split_array([7, 2, 5, 10, 8], 2) == 18
    assert split_array([1, 2, 3, 4, 5], 2) == 9
    print("Split array largest sum passed.")
