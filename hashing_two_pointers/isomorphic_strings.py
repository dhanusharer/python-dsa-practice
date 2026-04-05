"""Isomorphic Strings.

Determine if two strings are isomorphic (one-to-one character mapping).

Time Complexity: O(n)
Space Complexity: O(k)
"""


def is_isomorphic(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    s_to_t, t_to_s = {}, {}
    for ch_s, ch_t in zip(s, t):
        if s_to_t.get(ch_s, ch_t) != ch_t or t_to_s.get(ch_t, ch_s) != ch_s:
            return False
        s_to_t[ch_s] = ch_t
        t_to_s[ch_t] = ch_s
    return True


if __name__ == "__main__":
    assert is_isomorphic("egg", "add") is True
    assert is_isomorphic("foo", "bar") is False
    assert is_isomorphic("paper", "title") is True
    print("Isomorphic strings passed.")
