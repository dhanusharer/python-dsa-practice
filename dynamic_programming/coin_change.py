"""Coin Change (Minimum Coins & Number of Combinations).

1) Find the fewest coins needed to make up an amount.
2) Count the number of distinct combinations that sum to an amount.

Time Complexity: O(amount * len(coins))
Space Complexity: O(amount)
"""

from typing import List


def coin_change_min(coins: List[int], amount: int) -> int:
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] <= amount else -1


def coin_change_ways(coins: List[int], amount: int) -> int:
    dp = [0] * (amount + 1)
    dp[0] = 1
    for c in coins:
        for a in range(c, amount + 1):
            dp[a] += dp[a - c]
    return dp[amount]


if __name__ == "__main__":
    assert coin_change_min([1, 2, 5], 11) == 3
    assert coin_change_min([2], 3) == -1
    assert coin_change_ways([1, 2, 5], 5) == 4
    print("Coin change passed.")
