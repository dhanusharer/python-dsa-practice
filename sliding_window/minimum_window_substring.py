"""Minimum Window Substring.

Find the smallest substring of s that contains all characters of t (with multiplicity).

Time Complexity: O(|s| + |t|)
Space Complexity: O(|s| + |t|)
"""

from collections import Counter


def min_window(s: str, t: str) -> str:
    if not s or not t:
        return ""
    need = Counter(t)
    required = len(need)
    window = {}
    formed = 0
    left = 0
    best_len = float("inf")
    best_bounds = (0, 0)

    for right, ch in enumerate(s):
        window[ch] = window.get(ch, 0) + 1
        if ch in need and window[ch] == need[ch]:
            formed += 1

        while formed == required:
            if right - left + 1 < best_len:
                best_len = right - left + 1
                best_bounds = (left, right + 1)
            left_ch = s[left]
            window[left_ch] -= 1
            if left_ch in need and window[left_ch] < need[left_ch]:
                formed -= 1
            left += 1

    return "" if best_len == float("inf") else s[best_bounds[0] : best_bounds[1]]


if __name__ == "__main__":
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "a") == "a"
    assert min_window("a", "aa") == ""
    print("Minimum window substring passed.")
