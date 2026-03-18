"""Trapping Rain Water.

Calculate how much rainwater can be trapped between elevation bars.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def trap(height: List[int]) -> int:
    if not height:
        return 0
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0

    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


if __name__ == "__main__":
    assert trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert trap([4, 2, 0, 3, 2, 5]) == 9
    print("Trapped water:", trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
