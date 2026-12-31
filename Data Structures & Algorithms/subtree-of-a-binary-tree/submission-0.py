# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        #search in root until we find subroot
        #once found, try to build out the subroot tree in root -> check each node
        #if mismatch: return false,
        #if we get to end (no more to build): return true

        def areEqual(root1, root2):
            if not root1 and not root2:
                return True

            if (not root1 and root2) or (root1 and not root2):
                return False
            if root1.val != root2.val:
                return False

            return areEqual(root1.left, root2.left) and areEqual(root1.right, root2.right)

        def findSubroot(root):
            if not root:
                return False
            if root.val == subRoot.val:
                if areEqual(root, subRoot):
                    return True
            
            return findSubroot(root.left) or findSubroot(root.right)

        return findSubroot(root)
        
        


        