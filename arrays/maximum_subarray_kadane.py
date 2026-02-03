"""Maximum Subarray Sum (Kadane's Algorithm).

Find the contiguous subarray with the largest sum.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List, Tuple


def max_subarray(nums: List[int]) -> Tuple[int, int, int]:
    """Return (max_sum, start_index, end_index)."""
    best_sum = nums[0]
    curr_sum = nums[0]
    start = best_start = best_end = 0

    for i in range(1, len(nums)):
        if nums[i] > curr_sum + nums[i]:
            curr_sum = nums[i]
            start = i
        else:
            curr_sum += nums[i]

        if curr_sum > best_sum:
            best_sum = curr_sum
            best_start = start
            best_end = i

    return best_sum, best_start, best_end


if __name__ == "__main__":
    s, l, r = max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4])
    assert s == 6 and (l, r) == (3, 6)
    assert max_subarray([-3, -2, -5, -1])[0] == -1
    assert max_subarray([5, 4, -1, 7, 8])[0] == 23
    print(f"Max subarray sum={s} at [{l}..{r}]")
