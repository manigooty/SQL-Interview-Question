class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        res=0
        for i in range(32):
            set=0
            for j in range(len(nums)):
                if nums[j]&(1<<i)!=0:
                    set+=1
            if set%3:
                res+=(1<<i)
        if res>= 2**31:
            res -= 2**32
        return res
