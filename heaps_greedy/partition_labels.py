"""Partition Labels.

Partition a string into as many parts as possible so that each letter appears
in at most one part.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


def partition_labels(s: str) -> List[int]:
    last_idx = {ch: i for i, ch in enumerate(s)}
    partitions: List[int] = []
    start = end = 0

    for i, ch in enumerate(s):
        end = max(end, last_idx[ch])
        if i == end:
            partitions.append(end - start + 1)
            start = i + 1
    return partitions


if __name__ == "__main__":
    assert partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert partition_labels("eccbbbbdec") == [10]
    print("Partition labels passed.")
