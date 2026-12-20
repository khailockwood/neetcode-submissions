# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        #bfs or dfs on both trees at the same time, check if each node equals each other, return false if not

        def dfs(rootP, rootQ):
            if not rootP and not rootQ:
                return True

            if (rootP and not rootQ) or (rootQ and not rootP) or rootP.val != rootQ.val:
                return False

            return dfs(rootP.left, rootQ.left) and dfs(rootP.right, rootQ.right)

        return dfs(p, q)
        


