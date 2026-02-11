"""Sort Colors (Dutch National Flag Algorithm).

Sort an array containing only 0s, 1s, and 2s in a single pass using O(1) space.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def sort_colors(nums: List[int]) -> List[int]:
    low, mid, high = 0, 0, len(nums) - 1
    while mid <= high:
        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif nums[mid] == 1:
            mid += 1
        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
    return nums


if __name__ == "__main__":
    arr = [2, 0, 2, 1, 1, 0]
    assert sort_colors(arr) == [0, 0, 1, 1, 2, 2]
    assert sort_colors([2, 0, 1]) == [0, 1, 2]
    print("Sorted colors:", arr)
