"""Serialize and Deserialize Binary Tree.

Encode a binary tree to a compact string and reconstruct the exact tree.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List, Optional


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


def serialize(root: Optional[TreeNode]) -> str:
    tokens: List[str] = []

    def dfs(node: Optional[TreeNode]) -> None:
        if not node:
            tokens.append("#")
            return
        tokens.append(str(node.val))
        dfs(node.left)
        dfs(node.right)

    dfs(root)
    return ",".join(tokens)


def deserialize(data: str) -> Optional[TreeNode]:
    tokens = iter(data.split(","))

    def dfs() -> Optional[TreeNode]:
        val = next(tokens)
        if val == "#":
            return None
        node = TreeNode(int(val))
        node.left = dfs()
        node.right = dfs()
        return node

    return dfs()


if __name__ == "__main__":
    tree = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
    encoded = serialize(tree)
    decoded = deserialize(encoded)
    assert serialize(decoded) == encoded
    print("Serialize/deserialize binary tree passed:", encoded)
