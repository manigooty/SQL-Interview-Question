class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res=[]
        def fun(idx,ar,nums):
            if idx==len(nums):
                res.append(ar)
                return
            return fun(idx+1,ar+[nums[idx]],nums),fun(idx+1,ar,nums)
        fun(0,[],nums)
        return res
        