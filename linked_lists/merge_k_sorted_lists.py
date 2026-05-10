"""Merge K Sorted Linked Lists.

Merge k sorted linked lists into one sorted list using a min-heap.

Time Complexity: O(N log k) where N is total nodes
Space Complexity: O(k)
"""

import heapq
from typing import List, Optional


class ListNode:
    def __init__(self, val: int = 0, nxt: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = nxt


def build(values: List[int]) -> Optional[ListNode]:
    dummy = curr = ListNode()
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def dump(head: Optional[ListNode]) -> List[int]:
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    heap = []
    for idx, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, idx, node))

    dummy = tail = ListNode()
    while heap:
        _, idx, node = heapq.heappop(heap)
        tail.next = node
        tail = tail.next
        if node.next:
            heapq.heappush(heap, (node.next.val, idx, node.next))
    return dummy.next


if __name__ == "__main__":
    merged = merge_k_lists([build([1, 4, 5]), build([1, 3, 4]), build([2, 6])])
    assert dump(merged) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert dump(merge_k_lists([])) == []
    print("Merge k sorted lists passed.")
