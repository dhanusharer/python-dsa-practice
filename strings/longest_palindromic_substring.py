"""Longest Palindromic Substring.

Find the longest palindromic substring by expanding around every possible center.

Time Complexity: O(n^2)
Space Complexity: O(1)
"""


def longest_palindrome(s: str) -> str:
    if len(s) < 2:
        return s

    start = 0
    max_len = 1

    def expand(left: int, right: int) -> None:
        nonlocal start, max_len
        while left >= 0 and right < len(s) and s[left] == s[right]:
            if right - left + 1 > max_len:
                start = left
                max_len = right - left + 1
            left -= 1
            right += 1

    for i in range(len(s)):
        expand(i, i)
        expand(i, i + 1)

    return s[start : start + max_len]


if __name__ == "__main__":
    assert longest_palindrome("babad") in ("bab", "aba")
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("racecar") == "racecar"
    print("Longest palindrome in 'babad':", longest_palindrome("babad"))
