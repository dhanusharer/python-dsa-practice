"""Min Stack.

Design a stack supporting push, pop, top, and retrieving the minimum element in O(1).

Time Complexity: O(1) for all operations
Space Complexity: O(n)
"""


class MinStack:
    def __init__(self) -> None:
        self._stack = []
        self._mins = []

    def push(self, val: int) -> None:
        self._stack.append(val)
        curr_min = val if not self._mins else min(val, self._mins[-1])
        self._mins.append(curr_min)

    def pop(self) -> int:
        self._mins.pop()
        return self._stack.pop()

    def top(self) -> int:
        return self._stack[-1]

    def get_min(self) -> int:
        return self._mins[-1]


if __name__ == "__main__":
    st = MinStack()
    st.push(-2)
    st.push(0)
    st.push(-3)
    assert st.get_min() == -3
    st.pop()
    assert st.top() == 0
    assert st.get_min() == -2
    print("MinStack passed.")
