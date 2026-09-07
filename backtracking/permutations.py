"""Permutations.

Generate all permutations of a list of distinct integers.

Time Complexity: O(n * n!)
Space Complexity: O(n)
"""

from typing import List


def permute(nums: List[int]) -> List[List[int]]:
    result: List[List[int]] = []

    def backtrack(first: int) -> None:
        if first == len(nums):
            result.append(nums[:])
            return
        for i in range(first, len(nums)):
            nums[first], nums[i] = nums[i], nums[first]
            backtrack(first + 1)
            nums[first], nums[i] = nums[i], nums[first]

    backtrack(0)
    return result


if __name__ == "__main__":
    res = permute([1, 2, 3])
    assert len(res) == 6
    assert sorted(res) == [
        [1, 2, 3], [1, 3, 2], [2, 1, 3],
        [2, 3, 1], [3, 1, 2], [3, 2, 1],
    ]
    print("Permutations passed.")
