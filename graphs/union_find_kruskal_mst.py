"""Disjoint Set Union (Union-Find) & Kruskal's Minimum Spanning Tree.

Implement Union-Find with path compression and union by rank, and use it to
compute Kruskal's Minimum Spanning Tree.

Time Complexity: O(E log E)
Space Complexity: O(V)
"""

from typing import List, Tuple


class DisjointSet:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


def kruskal_mst(n: int, edges: List[Tuple[int, int, int]]) -> Tuple[int, List[Tuple[int, int, int]]]:
    dsu = DisjointSet(n)
    mst_edges: List[Tuple[int, int, int]] = []
    total_weight = 0

    for w, u, v in sorted((w, u, v) for u, v, w in edges):
        if dsu.union(u, v):
            total_weight += w
            mst_edges.append((u, v, w))
            if len(mst_edges) == n - 1:
                break
    return total_weight, mst_edges


if __name__ == "__main__":
    cost, chosen = kruskal_mst(4, [(0, 1, 10), (0, 2, 6), (0, 3, 5), (1, 3, 15), (2, 3, 4)])
    assert cost == 19 and len(chosen) == 3
    print("Kruskal MST weight:", cost)
