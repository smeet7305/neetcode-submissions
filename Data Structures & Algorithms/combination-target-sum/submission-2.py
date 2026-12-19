class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ans=[]
        curr=[]
        nums.sort()

        def backtrack(start,target):
            if target==0:
                ans.append(curr.copy())
                return
        
            for i in range(start,len(nums)):
                if nums[i]>target:
                    break
                
                curr.append(nums[i])
                backtrack(i,target-nums[i])
                curr.pop()

        backtrack(0,target)
        return ans