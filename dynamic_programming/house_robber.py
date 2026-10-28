"""House Robber I & II.

Maximize stolen amount without robbing two adjacent houses (linear and circular).

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def rob_linear(nums: List[int]) -> int:
    prev2 = prev1 = 0
    for val in nums:
        prev2, prev1 = prev1, max(prev1, prev2 + val)
    return prev1


def rob_circular(nums: List[int]) -> int:
    if len(nums) == 1:
        return nums[0]
    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))


if __name__ == "__main__":
    assert rob_linear([1, 2, 3, 1]) == 4
    assert rob_linear([2, 7, 9, 3, 1]) == 12
    assert rob_circular([2, 3, 2]) == 3
    assert rob_circular([1, 2, 3, 1]) == 4
    print("House Robber I & II passed.")
