"""Subsets (Power Set).

Generate all possible subsets (the power set) of a list of distinct integers.

Time Complexity: O(n * 2^n)
Space Complexity: O(n) recursion stack
"""

from typing import List


def subsets(nums: List[int]) -> List[List[int]]:
    result: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int) -> None:
        result.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()

    backtrack(0)
    return result


if __name__ == "__main__":
    res = subsets([1, 2, 3])
    assert len(res) == 8
    assert [] in res and [1, 2, 3] in res
    print("Subsets count for [1,2,3]:", len(res))
