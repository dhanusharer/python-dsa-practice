"""Combination Sum.

Find all unique combinations of candidates where chosen numbers sum to target
(same candidate may be chosen unlimited times).

Time Complexity: Exponential in target / min(candidates)
Space Complexity: O(target / min(candidates))
"""

from typing import List


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    candidates.sort()
    result: List[List[int]] = []
    path: List[int] = []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            val = candidates[i]
            if val > remaining:
                break
            path.append(val)
            backtrack(i, remaining - val)
            path.pop()

    backtrack(0, target)
    return result


if __name__ == "__main__":
    assert combination_sum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    assert combination_sum([2, 3, 5], 8) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    print("Combination sum passed.")
