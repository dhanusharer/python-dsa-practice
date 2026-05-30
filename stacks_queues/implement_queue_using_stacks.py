"""Implement Queue Using Stacks.

Implement a FIFO queue using two LIFO stacks with amortized O(1) operations.

Time Complexity: Amortized O(1) per push/pop/peek
Space Complexity: O(n)
"""

from typing import List


class MyQueue:
    def __init__(self) -> None:
        self._in_stack: List[int] = []
        self._out_stack: List[int] = []

    def push(self, x: int) -> None:
        self._in_stack.append(x)

    def _transfer(self) -> None:
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())

    def pop(self) -> int:
        self._transfer()
        return self._out_stack.pop()

    def peek(self) -> int:
        self._transfer()
        return self._out_stack[-1]

    def empty(self) -> bool:
        return not self._in_stack and not self._out_stack


if __name__ == "__main__":
    q = MyQueue()
    q.push(1)
    q.push(2)
    assert q.peek() == 1
    assert q.pop() == 1
    assert q.empty() is False
    assert q.pop() == 2
    assert q.empty() is True
    print("Queue using two stacks passed.")
