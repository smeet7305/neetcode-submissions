class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        i=0
        open_cnt=0
        close_cnt=0
        ans=[]
        curr=[]

        def backtrack(open_cnt,close_cnt):
            if len(curr)==2*n:
                ans.append("".join(curr))
            
            if open_cnt<n:
                curr.append("(")
                backtrack(open_cnt+1,close_cnt)
                curr.pop()

            if close_cnt<open_cnt:
                curr.append(")")
                backtrack(open_cnt,close_cnt+1)
                curr.pop()
        
        backtrack(0,0)
        return ans        