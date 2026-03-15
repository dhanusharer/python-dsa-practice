"""Encode and Decode Strings.

Design an algorithm to encode a list of arbitrary strings into a single string
and decode it back losslessly using length-prefixed framing.

Time Complexity: O(N) total characters
Space Complexity: O(N)
"""

from typing import List


def encode(strs: List[str]) -> str:
    return "".join(f"{len(s)}#{s}" for s in strs)


def decode(encoded: str) -> List[str]:
    result: List[str] = []
    i = 0
    while i < len(encoded):
        delim = encoded.find("#", i)
        length = int(encoded[i:delim])
        start = delim + 1
        result.append(encoded[start : start + length])
        i = start + length
    return result


if __name__ == "__main__":
    sample = ["hello", "world#123", "", "4#nested"]
    assert decode(encode(sample)) == sample
    assert decode(encode([])) == []
    print("Encode/Decode passed.")
