# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        #post-order DFS -> increment a path length every time
        diameter = 0

        def dfs(root):
            if not root:
                return 0

            leftHeight = dfs(root.left)
            rightHeight = dfs(root.right)
            nonlocal diameter
            diameter = max(diameter, leftHeight + rightHeight)
            return 1 + max(leftHeight, rightHeight) #passing the max height of a node back up to the parent so we can do the diameter update

        dfs(root)

        return diameter

            
        