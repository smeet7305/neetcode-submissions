# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        ans=[]
        cur=root

        while cur:
            if not cur.left:
                ans.append(cur.val)
                cur=cur.right
            
            else: #cur.left exist
                prev=cur.left
                while prev.right and prev.right!=cur:
                    prev=prev.right
                
                if not prev.right: #thread not exist
                    prev.right=cur
                    cur=cur.left
                
                else: #thread exists....remove it
                    prev.right=None
                    ans.append(cur.val)
                    cur=cur.right
        
        return ans[k-1]




        