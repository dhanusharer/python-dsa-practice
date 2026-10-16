"""Word Ladder.

Find the length of the shortest transformation sequence from begin_word to end_word
changing one letter at a time where each intermediate word is in word_list.

Time Complexity: O(N * L^2)
Space Complexity: O(N * L)
"""

from collections import defaultdict, deque
from typing import List


def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    word_set = set(word_list)
    if end_word not in word_set:
        return 0

    buckets = defaultdict(list)
    word_len = len(begin_word)
    for word in word_set:
        for i in range(word_len):
            buckets[word[:i] + "*" + word[i + 1 :]].append(word)

    queue = deque([(begin_word, 1)])
    visited = {begin_word}

    while queue:
        word, steps = queue.popleft()
        for i in range(word_len):
            pattern = word[:i] + "*" + word[i + 1 :]
            for nxt in buckets[pattern]:
                if nxt == end_word:
                    return steps + 1
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append((nxt, steps + 1))
            buckets[pattern].clear()
    return 0


if __name__ == "__main__":
    assert ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]) == 5
    assert ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
    print("Word ladder passed.")
