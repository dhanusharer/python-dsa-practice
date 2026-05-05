"""Add Two Numbers.

Add two non-negative integers stored in reverse order in linked lists.

Time Complexity: O(max(m, n))
Space Complexity: O(max(m, n))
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


def add_two_numbers(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
    dummy = tail = ListNode()
    carry = 0
    while l1 or l2 or carry:
        v1 = l1.val if l1 else 0
        v2 = l2.val if l2 else 0
        carry, digit = divmod(v1 + v2 + carry, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next


if __name__ == "__main__":
    assert dump(add_two_numbers(build([2, 4, 3]), build([5, 6, 4]))) == [7, 0, 8]
    assert dump(add_two_numbers(build([9, 9, 9]), build([1]))) == [0, 0, 0, 1]
    print("Add two numbers passed.")
