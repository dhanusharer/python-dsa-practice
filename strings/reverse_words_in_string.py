"""Reverse Words in a String.

Reverse the order of words in a string while trimming extra spaces.

Time Complexity: O(n)
Space Complexity: O(n)
"""


def reverse_words(s: str) -> str:
    words = s.split()
    words.reverse()
    return " ".join(words)


if __name__ == "__main__":
    assert reverse_words("  the sky   is blue  ") == "blue is sky the"
    assert reverse_words("hello world") == "world hello"
    assert reverse_words("   ") == ""
    print("Reversed:", reverse_words("  the sky   is blue  "))
