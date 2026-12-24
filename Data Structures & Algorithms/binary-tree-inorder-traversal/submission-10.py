# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans=[]
        cur=root

        while cur:
            if not cur.left:
                ans.append(cur.val)
                cur=cur.right
            
            else:   #cur.left exist
                ip=cur.left
                while ip.right and ip.right!=cur:
                    ip=ip.right
                
                if not ip.right: #thread does not exist so create one
                    ip.right=cur
                    cur=cur.left
                
                else: #thread exist so delete
                    ip.right=None
                    ans.append(cur.val)
                    cur=cur.right
        
        return ans
                





        