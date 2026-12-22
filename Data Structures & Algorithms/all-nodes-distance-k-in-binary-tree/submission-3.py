# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def distanceK(self, root: Optional[TreeNode], target: Optional[TreeNode], k: int) -> List[int]:
        if not root:
            return []
        
        #parent bfs:
        parent={}
        q=deque([root])
        while q:
            node=q.popleft()

            if node.left:
                parent[node.left]=node
                q.append(node.left)

            if node.right: 
                parent[node.right]=node
                q.append(node.right)

        #second bfs for exloring at the asked distance

        q=deque([target])
        visited={target}
        dist=0
        while q:
            if dist==k:
                return[node.val for node in q]

                    
            size=len(q)

            for i in range(size):
                node=q.popleft()
                neighbours=[node.left,node.right,parent.get(node)]
            
                for neigh in neighbours:
                    if neigh and neigh not in visited:
                        visited.add(neigh)
                        q.append(neigh)

            dist+=1
        return []






        
        
