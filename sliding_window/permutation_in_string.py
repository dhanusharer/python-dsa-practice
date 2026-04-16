"""Permutation in String.

Return True if s2 contains any permutation of s1 as a substring.

Time Complexity: O(n)
Space Complexity: O(1)
"""


def check_inclusion(s1: str, s2: str) -> bool:
    if len(s1) > len(s2):
        return False
    need = [0] * 26
    win = [0] * 26
    for i in range(len(s1)):
        need[ord(s1[i]) - ord("a")] += 1
        win[ord(s2[i]) - ord("a")] += 1

    if need == win:
        return True
    for i in range(len(s1), len(s2)):
        win[ord(s2[i]) - ord("a")] += 1
        win[ord(s2[i - len(s1)]) - ord("a")] -= 1
        if win == need:
            return True
    return False


if __name__ == "__main__":
    assert check_inclusion("ab", "eidbaooo") is True
    assert check_inclusion("ab", "eidboaoo") is False
    print("Permutation in string passed.")
