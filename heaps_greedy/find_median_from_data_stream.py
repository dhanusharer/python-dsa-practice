"""Find Median from Data Stream.

Maintain a streaming median in O(log n) per insertion and O(1) per query
using a max-heap for the lower half and a min-heap for the upper half.

Time Complexity: O(log n) add_num, O(1) find_median
Space Complexity: O(n)
"""

import heapq
from typing import List


class MedianFinder:
    def __init__(self) -> None:
        self.small: List[int] = []  # max-heap (negated)
        self.large: List[int] = []  # min-heap

    def add_num(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def find_median(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0


if __name__ == "__main__":
    mf = MedianFinder()
    mf.add_num(1)
    mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0
    print("MedianFinder passed.")
