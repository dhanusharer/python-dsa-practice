"""Merge Two Sorted Linked Lists.

Merge two sorted singly linked lists into a single sorted linked list.

Time Complexity: O(n + m)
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


def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = tail = ListNode()
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
    tail.next = l1 or l2
    return dummy.next


if __name__ == "__main__":
    merged = merge_two_lists(build([1, 2, 4]), build([1, 3, 4]))
    assert dump(merged) == [1, 1, 2, 3, 4, 4]
    assert dump(merge_two_lists(None, build([0]))) == [0]
    print("Merge two sorted lists passed.")
