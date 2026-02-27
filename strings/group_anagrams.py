"""Group Anagrams.

Group strings that are anagrams of one another using character count tuples.

Time Complexity: O(n * k) where k is max word length
Space Complexity: O(n * k)
"""

from collections import defaultdict
from typing import List


def group_anagrams(strs: List[str]) -> List[List[str]]:
    groups = defaultdict(list)
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())


if __name__ == "__main__":
    grouped = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    normalized = sorted(sorted(g) for g in grouped)
    assert normalized == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    print("Grouped anagrams:", normalized)
