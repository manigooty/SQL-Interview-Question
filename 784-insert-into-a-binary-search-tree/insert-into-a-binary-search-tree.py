# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        def fun(root):
            if root is None:
                return TreeNode(val)
            if root.val>val:
                root.left=fun(root.left)
            else:
                root.right=fun(root.right)
            return root
        return fun(root)
        