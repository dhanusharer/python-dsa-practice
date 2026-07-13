"""Kth Smallest Element in a BST.

Find the kth smallest value in a Binary Search Tree using iterative inorder traversal.

Time Complexity: O(h + k)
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


def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    stack: List[TreeNode] = []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        k -= 1
        if k == 0:
            return curr.val
        curr = curr.right
    raise ValueError("k exceeds number of nodes in BST")


if __name__ == "__main__":
    bst = TreeNode(5, TreeNode(3, TreeNode(2, TreeNode(1)), TreeNode(4)), TreeNode(6))
    assert kth_smallest(bst, 3) == 3
    assert kth_smallest(bst, 1) == 1
    print("Kth smallest in BST passed.")
