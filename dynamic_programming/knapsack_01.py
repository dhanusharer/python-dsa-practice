"""0/1 Knapsack Problem.

Maximize total value of items chosen without exceeding knapsack weight capacity.

Time Complexity: O(n * capacity)
Space Complexity: O(capacity)
"""

from typing import List


def knapsack_01(weights: List[int], values: List[int], capacity: int) -> int:
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for cap in range(capacity, w - 1, -1):
            dp[cap] = max(dp[cap], dp[cap - w] + v)
    return dp[capacity]


if __name__ == "__main__":
    assert knapsack_01([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert knapsack_01([2, 3, 4, 5], [3, 4, 5, 6], 5) == 7
    print("0/1 Knapsack passed.")
