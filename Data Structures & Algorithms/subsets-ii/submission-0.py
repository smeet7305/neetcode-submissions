class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        curr=[]
        nums.sort()

        def backtrack(i):
            if i==len(nums):
                ans.append(curr.copy())
                return
            
            curr.append(nums[i])
            backtrack(i + 1)
            curr.pop()
            
            j = i + 1
            while j < len(nums) and nums[j] == nums[i]:
                j += 1
            backtrack(j)
        backtrack(0)
        return ans
            


            
