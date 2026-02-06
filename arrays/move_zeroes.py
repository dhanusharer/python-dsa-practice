"""Move Zeroes.

Move all zeros to the end of the array while preserving the relative order
of non-zero elements.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def move_zeroes(nums: List[int]) -> List[int]:
    insert_pos = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
            insert_pos += 1
    return nums


if __name__ == "__main__":
    arr = [0, 1, 0, 3, 12]
    assert move_zeroes(arr) == [1, 3, 12, 0, 0]
    assert move_zeroes([0, 0, 0]) == [0, 0, 0]
    assert move_zeroes([1, 2, 3]) == [1, 2, 3]
    print("Moved zeroes:", arr)
