"""Next Permutation.

Rearrange numbers into the lexicographically next greater permutation in-place.
If none exists, rearrange into the lowest possible order (ascending).

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def next_permutation(nums: List[int]) -> List[int]:
    n = len(nums)
    pivot = n - 2
    while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
        pivot -= 1

    if pivot >= 0:
        swap_idx = n - 1
        while nums[swap_idx] <= nums[pivot]:
            swap_idx -= 1
        nums[pivot], nums[swap_idx] = nums[swap_idx], nums[pivot]

    left, right = pivot + 1, n - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    return nums


if __name__ == "__main__":
    assert next_permutation([1, 2, 3]) == [1, 3, 2]
    assert next_permutation([3, 2, 1]) == [1, 2, 3]
    assert next_permutation([1, 1, 5]) == [1, 5, 1]
    assert next_permutation([1, 3, 2]) == [2, 1, 3]
    print("Next permutation passed.")
