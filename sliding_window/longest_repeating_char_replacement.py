"""Longest Repeating Character Replacement.

Find the length of the longest substring containing the same letter after
performing at most k character replacements.

Time Complexity: O(n)
Space Complexity: O(1) (26 letters)
"""

from collections import defaultdict


def character_replacement(s: str, k: int) -> int:
    counts = defaultdict(int)
    left = 0
    max_freq = 0
    best = 0

    for right, ch in enumerate(s):
        counts[ch] += 1
        max_freq = max(max_freq, counts[ch])
        while (right - left + 1) - max_freq > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert character_replacement("ABAB", 2) == 4
    assert character_replacement("AABABBA", 1) == 4
    print("Longest repeating char replacement passed.")
