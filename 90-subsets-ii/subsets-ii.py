class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res=[]
        nums.sort()
        def fun(idx,temp):
            if idx==len(nums):
                res.append(temp)
                return
            fun(idx+1,temp+[nums[idx]])
            while idx+1<len(nums) and nums[idx]==nums[idx+1]:
                idx+=1
            fun(idx+1,temp)
        fun(0,[])
        return res

        