class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if digits is None:
            return []
        d = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        res=[]
        def fun(idx,cur):
            if idx==len(digits):
                res.append(cur)
                return
            for char in d[digits[idx]]:
                fun(idx+1,cur+char)
        fun(0,'')
        return res
        