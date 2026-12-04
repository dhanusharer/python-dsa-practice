"""Fenwick Tree (Binary Indexed Tree).

Support O(log n) prefix sum queries, range sum queries, and point increments.

Time Complexity: O(log n) update & prefix_sum
Space Complexity: O(n)
"""

from typing import List


class FenwickTree:
    def __init__(self, nums: List[int]) -> None:
        self.n = len(nums)
        self.bit = [0] * (self.n + 1)
        for i, val in enumerate(nums):
            self.add(i, val)

    def add(self, index: int, delta: int) -> None:
        i = index + 1
        while i <= self.n:
            self.bit[i] += delta
            i += i & -i

    def prefix_sum(self, index: int) -> int:
        total = 0
        i = index + 1
        while i > 0:
            total += self.bit[i]
            i -= i & -i
        return total

    def range_sum(self, left: int, right: int) -> int:
        return self.prefix_sum(right) - (self.prefix_sum(left - 1) if left > 0 else 0)


if __name__ == "__main__":
    ft = FenwickTree([2, 1, 1, 3, 2, 3, 4, 5, 6, 7, 8, 9])
    assert ft.prefix_sum(5) == 12
    ft.add(3, 6)
    assert ft.prefix_sum(5) == 18
    assert ft.range_sum(2, 5) == 15
    print("Fenwick tree passed.")
