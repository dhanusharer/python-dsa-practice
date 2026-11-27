"""Burst Balloons (Interval DP).

Find the maximum coins collectible by bursting balloons optimally.

Time Complexity: O(n^3)
Space Complexity: O(n^2)
"""

from typing import List


def max_coins(nums: List[int]) -> int:
    padded = [1] + nums + [1]
    n = len(padded)
    dp = [[0] * n for _ in range(n)]

    for length in range(2, n):
        for left in range(0, n - length):
            right = left + length
            for last in range(left + 1, right):
                coins = padded[left] * padded[last] * padded[right]
                dp[left][right] = max(
                    dp[left][right], dp[left][last] + coins + dp[last][right]
                )
    return dp[0][n - 1]


if __name__ == "__main__":
    assert max_coins([3, 1, 5, 8]) == 167
    assert max_coins([1, 5]) == 10
    print("Burst balloons passed.")
