"""Container With Most Water.

Find two vertical lines that together with the x-axis hold the most water.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def max_area(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        width = right - left
        best = max(best, width * min(height[left], height[right]))
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best


if __name__ == "__main__":
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert max_area([1, 1]) == 1
    print("Max water area:", max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))
