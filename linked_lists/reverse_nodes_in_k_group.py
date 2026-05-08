"""Reverse Nodes in k-Group.

Reverse nodes of a linked list k at a time; remaining nodes fewer than k stay as-is.

Time Complexity: O(n)
Space Complexity: O(1)
"""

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


def reverse_k_group(head: Optional[ListNode], k: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    group_prev = dummy

    while True:
        kth = group_prev
        for _ in range(k):
            kth = kth.next
            if not kth:
                return dummy.next

        group_next = kth.next
        prev, curr = group_next, group_prev.next
        while curr is not group_next:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        old_group_head = group_prev.next
        group_prev.next = kth
        group_prev = old_group_head


if __name__ == "__main__":
    assert dump(reverse_k_group(build([1, 2, 3, 4, 5]), 2)) == [2, 1, 4, 3, 5]
    assert dump(reverse_k_group(build([1, 2, 3, 4, 5]), 3)) == [3, 2, 1, 4, 5]
    print("Reverse nodes in k-group passed.")
