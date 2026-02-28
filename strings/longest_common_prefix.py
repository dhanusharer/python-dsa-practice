"""Longest Common Prefix.

Find the longest common prefix string amongst an array of strings.

Time Complexity: O(S) where S is total characters across all strings
Space Complexity: O(1)
"""

from typing import List


def longest_common_prefix(strs: List[str]) -> str:
    if not strs:
        return ""
    prefix = strs[0]
    for word in strs[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


if __name__ == "__main__":
    assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert longest_common_prefix(["alone"]) == "alone"
    print("LCP:", longest_common_prefix(["flower", "flow", "flight"]))
