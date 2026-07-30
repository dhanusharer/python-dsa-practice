"""Kth Largest Element in an Array.

Find the kth largest element in an unsorted array using a size-k min-heap.

Time Complexity: O(n log k)
Space Complexity: O(k)
"""

import heapq
from typing import List


def find_kth_largest(nums: List[int], k: int) -> int:
    heap: List[int] = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


if __name__ == "__main__":
    assert find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    print("Kth largest element passed.")
