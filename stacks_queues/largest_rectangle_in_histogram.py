"""Largest Rectangle in Histogram.

Find the area of the largest rectangle that can be formed in a histogram.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def largest_rectangle_area(heights: List[int]) -> int:
    stack: List[int] = []
    max_area = 0
    extended = heights + [0]

    for i, h in enumerate(extended):
        while stack and extended[stack[-1]] > h:
            height = extended[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            max_area = max(max_area, height * width)
        stack.append(i)
    return max_area


if __name__ == "__main__":
    assert largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10
    assert largest_rectangle_area([2, 4]) == 4
    print("Largest rectangle in histogram passed.")
