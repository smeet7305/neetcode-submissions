# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def valid(self,node,min,max):
        if not node:
            return True

        if (node.val<=min):
            return False
        if (node.val>=max):
            return False
        
        return( self.valid(node.left,min,node.val) and self.valid(node.right,node.val,max))

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.valid(root,float('-inf'),float('inf'))
        
        