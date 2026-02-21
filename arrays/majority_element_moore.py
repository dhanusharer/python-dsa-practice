"""Majority Element (Boyer-Moore Voting Algorithm).

Find the element that appears more than floor(n / 2) times in the array.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def majority_element(nums: List[int]) -> int:
    candidate = nums[0]
    count = 0
    for num in nums:
        if count == 0:
            candidate = num
        count += 1 if num == candidate else -1
    return candidate


if __name__ == "__main__":
    assert majority_element([3, 2, 3]) == 3
    assert majority_element([2, 2, 1, 1, 1, 2, 2]) == 2
    print("Majority element:", majority_element([2, 2, 1, 1, 1, 2, 2]))
