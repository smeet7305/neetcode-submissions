class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        count=defaultdict(int)
        ans=[]

        for i in nums:
            count[i]+=1

            if count[i]>len(nums)//3 and i not in ans:
                ans.append(i)
        
        return ans

        