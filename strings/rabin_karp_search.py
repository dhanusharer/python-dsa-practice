"""Rabin-Karp Pattern Search.

Search for all occurrences of a pattern in a text using polynomial rolling hash.

Average Time Complexity: O(n + m)
Space Complexity: O(1)
"""

from typing import List


def rabin_karp(text: str, pattern: str, base: int = 256, mod: int = 10**9 + 7) -> List[int]:
    n, m = len(text), len(pattern)
    if m == 0 or m > n:
        return []

    high_pow = pow(base, m - 1, mod)
    pat_hash = 0
    win_hash = 0
    for i in range(m):
        pat_hash = (pat_hash * base + ord(pattern[i])) % mod
        win_hash = (win_hash * base + ord(text[i])) % mod

    matches: List[int] = []
    for i in range(n - m + 1):
        if pat_hash == win_hash and text[i : i + m] == pattern:
            matches.append(i)
        if i < n - m:
            win_hash = (win_hash - ord(text[i]) * high_pow) % mod
            win_hash = (win_hash * base + ord(text[i + m])) % mod
    return matches


if __name__ == "__main__":
    assert rabin_karp("GEEKS FOR GEEKS", "GEEK") == [0, 10]
    assert rabin_karp("abababa", "aba") == [0, 2, 4]
    print("Rabin-Karp search passed.")
