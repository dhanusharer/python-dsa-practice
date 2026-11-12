"""Partition Equal Subset Sum.

Determine whether an array of positive integers can be partitioned into two
subsets with equal sum.

Time Complexity: O(n * sum(nums))
Space Complexity: O(sum(nums))
"""

from typing import List


def can_partition(nums: List[int]) -> bool:
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for num in nums:
        for s in range(target, num - 1, -1):
            if dp[s - num]:
                dp[s] = True
    return dp[target]


if __name__ == "__main__":
    assert can_partition([1, 5, 11, 5]) is True
    assert can_partition([1, 2, 3, 5]) is False
    print("Partition equal subset sum passed.")
