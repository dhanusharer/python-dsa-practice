"""Rotate Array by K Steps.

Rotate an array to the right by k steps in-place using the three-reversal method.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def _reverse(nums: List[int], left: int, right: int) -> None:
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1


def rotate_array(nums: List[int], k: int) -> List[int]:
    n = len(nums)
    if n == 0:
        return nums
    k %= n
    _reverse(nums, 0, n - 1)
    _reverse(nums, 0, k - 1)
    _reverse(nums, k, n - 1)
    return nums


if __name__ == "__main__":
    arr = [1, 2, 3, 4, 5, 6, 7]
    assert rotate_array(arr, 3) == [5, 6, 7, 1, 2, 3, 4]
    assert rotate_array([-1, -100, 3, 99], 2) == [3, 99, -1, -100]
    assert rotate_array([1], 5) == [1]
    print("Rotated array:", arr)
