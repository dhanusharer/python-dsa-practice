"""Linked List Cycle Detection & Entry Point (Floyd's Algorithm).

Detect whether a singly linked list has a cycle and return the entry node.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, nxt: Optional["ListNode"] = None) -> None:
        self.val = val
        self.next = nxt


def detect_cycle_entry(head: Optional[ListNode]) -> Optional[ListNode]:
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            entry = head
            while entry is not slow:
                entry = entry.next
                slow = slow.next
            return entry
    return None


if __name__ == "__main__":
    n1, n2, n3, n4 = ListNode(3), ListNode(2), ListNode(0), ListNode(-4)
    n1.next, n2.next, n3.next, n4.next = n2, n3, n4, n2
    assert detect_cycle_entry(n1) is n2

    a, b = ListNode(1), ListNode(2)
    a.next = b
    assert detect_cycle_entry(a) is None
    print("Cycle detection passed.")
