"""Lowest Common Ancestor of a Binary Tree.

Find the lowest common ancestor (LCA) of two given nodes in a binary tree.

Time Complexity: O(n)
Space Complexity: O(h)
"""

from typing import Optional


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


def lowest_common_ancestor(
    root: Optional[TreeNode], p: TreeNode, q: TreeNode
) -> Optional[TreeNode]:
    if not root or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:
        return root
    return left or right


if __name__ == "__main__":
    n4 = TreeNode(4)
    n5 = TreeNode(5, TreeNode(6), TreeNode(2, TreeNode(7), n4))
    n1 = TreeNode(1, TreeNode(0), TreeNode(8))
    root = TreeNode(3, n5, n1)
    assert lowest_common_ancestor(root, n5, n1) is root
    assert lowest_common_ancestor(root, n5, n4) is n5
    print("Lowest common ancestor passed.")
