"""Valid Anagram.

Check whether two strings are anagrams of each other.

Time Complexity: O(n)
Space Complexity: O(k) where k is alphabet size
"""

from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    return len(s) == len(t) and Counter(s) == Counter(t)


if __name__ == "__main__":
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert is_anagram("", "") is True
    print("Valid anagram checks passed.")
