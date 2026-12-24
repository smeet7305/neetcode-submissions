# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root==p or root==q:
            return root
        
        parent={root:None}
        queue = deque([root])

        while queue:
            node=queue.popleft()

            if node.left:
                parent[node.left]=node
                queue.append(node.left)
            
            if node.right:
                parent[node.right]=node
                queue.append(node.right)
            
        ancestors=set()
        while p:
            ancestors.add(p)
            p=parent[p]
        
        while q:
            if q in ancestors:
                return q
            
            q=parent[q]
        






        

        
        