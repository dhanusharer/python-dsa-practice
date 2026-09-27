"""Clone Graph.

Return a deep copy of a connected undirected graph.

Time Complexity: O(V + E)
Space Complexity: O(V)
"""

from typing import Dict, List, Optional


class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List["Node"]] = None) -> None:
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph(node: Optional[Node]) -> Optional[Node]:
    if not node:
        return None
    clones: Dict[Node, Node] = {}

    def dfs(curr: Node) -> Node:
        if curr in clones:
            return clones[curr]
        copy = Node(curr.val)
        clones[curr] = copy
        for nb in curr.neighbors:
            copy.neighbors.append(dfs(nb))
        return copy

    return dfs(node)


if __name__ == "__main__":
    n1, n2, n3, n4 = Node(1), Node(2), Node(3), Node(4)
    n1.neighbors = [n2, n4]
    n2.neighbors = [n1, n3]
    n3.neighbors = [n2, n4]
    n4.neighbors = [n1, n3]
    cloned = clone_graph(n1)
    assert cloned is not n1 and cloned.val == 1
    assert sorted(nb.val for nb in cloned.neighbors) == [2, 4]
    print("Clone graph passed.")
