"""Construct Binary Tree from Preorder and Inorder Traversal.

Rebuild a unique binary tree given its preorder and inorder traversals.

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


def build_tree(preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
    inorder_index = {val: idx for idx, val in enumerate(inorder)}
    pre_idx = 0

    def helper(left: int, right: int) -> Optional[TreeNode]:
        nonlocal pre_idx
        if left > right:
            return None
        root_val = preorder[pre_idx]
        pre_idx += 1
        root = TreeNode(root_val)
        mid = inorder_index[root_val]
        root.left = helper(left, mid - 1)
        root.right = helper(mid + 1, right)
        return root

    return helper(0, len(inorder) - 1)


def to_preorder(node: Optional[TreeNode]) -> List[int]:
    return [] if not node else [node.val] + to_preorder(node.left) + to_preorder(node.right)


if __name__ == "__main__":
    pre = [3, 9, 20, 15, 7]
    ino = [9, 3, 15, 20, 7]
    tree = build_tree(pre, ino)
    assert to_preorder(tree) == pre
    print("Build tree from preorder & inorder passed.")
