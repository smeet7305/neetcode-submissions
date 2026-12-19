class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        ans=[]
        curr=[]

        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        if digits=="":
            return []

        def backtrack(i):

            if i==len(digits):
                ans.append("".join(curr))
                return
            
            letters = phone[digits[i]]

            for ch in letters:
                curr.append(ch)

                backtrack(i+1)

                curr.pop()
        backtrack(0)
        return ans





