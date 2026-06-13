"""Invert Binary Tree.

Mirror a binary tree by swapping left and right subtrees at every node.

Time Complexity: O(n)
Space Complexity: O(h)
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


def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


def inorder(root: Optional[TreeNode]) -> List[int]:
    if not root:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)


if __name__ == "__main__":
    tree = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(7, TreeNode(6), TreeNode(9)))
    assert inorder(tree) == [1, 2, 3, 4, 6, 7, 9]
    invert_tree(tree)
    assert inorder(tree) == [9, 7, 6, 4, 3, 2, 1]
    print("Invert binary tree passed.")
