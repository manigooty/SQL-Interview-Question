class Solution:
    def partition(self, s: str) -> list[list[str]]:
        res=[]
        def fun(idx,temp):
            if idx==len(s):
                res.append(temp)
                return
            for i in range(idx,len(s)):
                sub=s[idx:i+1]
                if sub==sub[::-1]:
                    fun(i+1,temp+[sub])
        fun(0,[])
        return res

        