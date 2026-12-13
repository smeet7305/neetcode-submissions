class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        l=0
        r=0
        count=0
        res=0

        for r in range(len(nums)):
            if(nums[r]==1):
                count=r-l+1
            
            if(nums[r]==0):
                k-=1

            while(k<0):
                if(nums[l]==0):
                    k+=1
                l+=1

            count=r-l+1

            res=max(res,count)
        
        return res



            
