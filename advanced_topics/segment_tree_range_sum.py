"""Segment Tree (Range Sum Query & Point Update).

Build an iterative segment tree supporting O(log n) point updates and range sums.

Time Complexity: O(n) build, O(log n) update & range_sum
Space Complexity: O(n)
"""

from typing import List


class SegmentTree:
    def __init__(self, nums: List[int]) -> None:
        self.n = len(nums)
        self.tree = [0] * (2 * self.n)
        for i, val in enumerate(nums):
            self.tree[self.n + i] = val
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def update(self, index: int, value: int) -> None:
        pos = index + self.n
        self.tree[pos] = value
        pos //= 2
        while pos >= 1:
            self.tree[pos] = self.tree[2 * pos] + self.tree[2 * pos + 1]
            pos //= 2

    def range_sum(self, left: int, right: int) -> int:
        """Return sum over inclusive range [left, right]."""
        res = 0
        l_pos = left + self.n
        r_pos = right + self.n
        while l_pos <= r_pos:
            if l_pos % 2 == 1:
                res += self.tree[l_pos]
                l_pos += 1
            if r_pos % 2 == 0:
                res += self.tree[r_pos]
                r_pos -= 1
            l_pos //= 2
            r_pos //= 2
        return res


if __name__ == "__main__":
    st = SegmentTree([1, 3, 5, 7, 9, 11])
    assert st.range_sum(1, 3) == 15
    st.update(1, 10)
    assert st.range_sum(1, 3) == 22
    print("Segment tree passed.")
