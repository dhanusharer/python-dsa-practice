"""Capacity To Ship Packages Within D Days.

Determine the least ship weight capacity needed to ship all packages in order
within the given number of days.

Time Complexity: O(n log(sum(weights)))
Space Complexity: O(1)
"""

from typing import List


def ship_within_days(weights: List[int], days: int) -> int:
    def can_ship(capacity: int) -> bool:
        used_days = 1
        current = 0
        for w in weights:
            if current + w > capacity:
                used_days += 1
                current = w
            else:
                current += w
        return used_days <= days

    left, right = max(weights), sum(weights)
    while left < right:
        mid = (left + right) // 2
        if can_ship(mid):
            right = mid
        else:
            left = mid + 1
    return left


if __name__ == "__main__":
    assert ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert ship_within_days([3, 2, 2, 4, 1, 4], 3) == 6
    print("Capacity to ship packages passed.")
