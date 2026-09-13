"""Palindrome Partitioning.

Partition a string such that every substring in the partition is a palindrome.

Time Complexity: O(n * 2^n)
Space Complexity: O(n)
"""

from typing import List


def partition_palindromes(s: str) -> List[List[str]]:
    result: List[List[str]] = []
    path: List[str] = []

    def is_pal(left: int, right: int) -> bool:
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    def backtrack(start: int) -> None:
        if start == len(s):
            result.append(path[:])
            return
        for end in range(start, len(s)):
            if is_pal(start, end):
                path.append(s[start : end + 1])
                backtrack(end + 1)
                path.pop()

    backtrack(0)
    return result


if __name__ == "__main__":
    assert partition_palindromes("aab") == [["a", "a", "b"], ["aa", "b"]]
    assert partition_palindromes("a") == [["a"]]
    print("Palindrome partitioning passed.")
