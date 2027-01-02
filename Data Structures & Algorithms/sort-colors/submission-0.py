from collections import defaultdict
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        count=defaultdict(int)
        for i in nums:
            count[i]+=1
        
        idx=0

        for i in range(count[0]):
            nums[idx]=0
            idx+=1
        
        for i in range(count[1]):
            nums[idx]=1
            idx+=1
        
        for i in range(count[2]):
            nums[idx]=2
            idx+=1
        return nums
        

        