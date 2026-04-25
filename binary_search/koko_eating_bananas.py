"""Koko Eating Bananas.

Find the minimum integer eating speed k such that all banana piles can be
eaten within h hours.

Time Complexity: O(n log(max(piles)))
Space Complexity: O(1)
"""

import math
from typing import List


def min_eating_speed(piles: List[int], h: int) -> int:
    left, right = 1, max(piles)
    while left < right:
        mid = (left + right) // 2
        hours = sum(math.ceil(pile / mid) for pile in piles)
        if hours <= h:
            right = mid
        else:
            left = mid + 1
    return left


if __name__ == "__main__":
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
    print("Koko eating bananas passed.")
