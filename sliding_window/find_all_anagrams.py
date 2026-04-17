"""Find All Anagrams in a String.

Return all start indices of p's anagrams in s.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def find_anagrams(s: str, p: str) -> List[int]:
    if len(p) > len(s):
        return []
    p_count = [0] * 26
    w_count = [0] * 26
    for ch in p:
        p_count[ord(ch) - ord("a")] += 1

    result: List[int] = []
    k = len(p)
    for i, ch in enumerate(s):
        w_count[ord(ch) - ord("a")] += 1
        if i >= k:
            w_count[ord(s[i - k]) - ord("a")] -= 1
        if w_count == p_count:
            result.append(i - k + 1)
    return result


if __name__ == "__main__":
    assert find_anagrams("cbaebabacd", "abc") == [0, 6]
    assert find_anagrams("abab", "ab") == [0, 1, 2]
    print("Find all anagrams passed.")
