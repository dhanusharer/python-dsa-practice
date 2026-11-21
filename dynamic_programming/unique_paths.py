"""Unique Paths in a Grid (with Obstacles).

Count the number of unique down/right paths from top-left to bottom-right.

Time Complexity: O(m * n)
Space Complexity: O(n)
"""

from typing import List


def unique_paths(m: int, n: int) -> int:
    dp = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            dp[c] += dp[c - 1]
    return dp[-1]


def unique_paths_with_obstacles(grid: List[List[int]]) -> int:
    if not grid or grid[0][0] == 1:
        return 0
    cols = len(grid[0])
    dp = [0] * cols
    dp[0] = 1
    for row in grid:
        for c in range(cols):
            if row[c] == 1:
                dp[c] = 0
            elif c > 0:
                dp[c] += dp[c - 1]
    return dp[-1]


if __name__ == "__main__":
    assert unique_paths(3, 7) == 28
    assert unique_paths_with_obstacles([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    print("Unique paths passed.")
