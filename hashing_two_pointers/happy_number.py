"""Happy Number.

Determine if replacing a number with the sum of squares of its digits reaches 1
using Floyd's Tortoise and Hare cycle detection.

Time Complexity: O(log n)
Space Complexity: O(1)
"""


def _next_val(n: int) -> int:
    total = 0
    while n > 0:
        n, digit = divmod(n, 10)
        total += digit * digit
    return total


def is_happy(n: int) -> bool:
    slow = n
    fast = _next_val(n)
    while fast != 1 and slow != fast:
        slow = _next_val(slow)
        fast = _next_val(_next_val(fast))
    return fast == 1


if __name__ == "__main__":
    assert is_happy(19) is True
    assert is_happy(2) is False
    assert is_happy(1) is True
    print("Happy number checks passed.")
