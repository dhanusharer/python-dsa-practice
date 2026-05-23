"""Next Greater Element (Linear and Circular).

Find the next greater element for each element in a linear or circular array.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


def next_greater_circular(nums: List[int]) -> List[int]:
    n = len(nums)
    result = [-1] * n
    stack: List[int] = []

    for i in range(2 * n):
        curr = nums[i % n]
        while stack and nums[stack[-1]] < curr:
            result[stack.pop()] = curr
        if i < n:
            stack.append(i)
    return result


if __name__ == "__main__":
    assert next_greater_circular([1, 2, 1]) == [2, -1, 2]
    assert next_greater_circular([1, 2, 3, 4, 3]) == [2, 3, 4, -1, 4]
    print("Next greater element passed.")
