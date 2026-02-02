"""Best Time to Buy and Sell Stock.

Find the maximum profit achievable from a single buy followed by a single sell.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def max_profit(prices: List[int]) -> int:
    min_price = float("inf")
    best = 0
    for price in prices:
        if price < min_price:
            min_price = price
        elif price - min_price > best:
            best = price - min_price
    return int(best)


if __name__ == "__main__":
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    assert max_profit([2, 4, 1]) == 2
    assert max_profit([]) == 0
    print("Max profit:", max_profit([7, 1, 5, 3, 6, 4]))
