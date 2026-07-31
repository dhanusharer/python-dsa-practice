"""K Closest Points to Origin.

Find the k points closest to (0, 0) using a bounded max-heap.

Time Complexity: O(n log k)
Space Complexity: O(k)
"""

import heapq
from typing import List


def k_closest(points: List[List[int]], k: int) -> List[List[int]]:
    heap = []
    for x, y in points:
        dist_sq = x * x + y * y
        heapq.heappush(heap, (-dist_sq, x, y))
        if len(heap) > k:
            heapq.heappop(heap)
    return [[x, y] for _, x, y in heap]


if __name__ == "__main__":
    assert k_closest([[1, 3], [-2, 2]], 1) == [[-2, 2]]
    res = sorted(k_closest([[3, 3], [5, -1], [-2, 4]], 2))
    assert res == [[-2, 4], [3, 3]]
    print("K closest points passed.")
