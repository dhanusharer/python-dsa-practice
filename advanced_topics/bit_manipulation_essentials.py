"""Bit Manipulation Essentials.

Classic bitwise techniques:
- Single Number (XOR cancellation)
- Counting Set Bits (Brian Kernighan's algorithm)
- Power of Two check
- Reverse 32-bit unsigned integer bits

Time Complexity: O(n) / O(1)
Space Complexity: O(1)
"""

from typing import List


def single_number(nums: List[int]) -> int:
    acc = 0
    for num in nums:
        acc ^= num
    return acc


def count_set_bits(n: int) -> int:
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def is_power_of_two(n: int) -> bool:
    return n > 0 and (n & (n - 1)) == 0


def reverse_bits_32(n: int) -> int:
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


if __name__ == "__main__":
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert count_set_bits(0b101101) == 4
    assert is_power_of_two(16) is True and is_power_of_two(18) is False
    assert reverse_bits_32(43261596) == 964176192
    print("Bit manipulation essentials passed.")
