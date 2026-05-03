"""Remove Nth Node From End of List.

Remove the nth node from the end of a linked list in a single pass using two pointers.

Time Complexity: O(L)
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


def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next
    while fast and fast.next:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next


if __name__ == "__main__":
    assert dump(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert dump(remove_nth_from_end(build([1]), 1)) == []
    print("Remove nth node from end passed.")
