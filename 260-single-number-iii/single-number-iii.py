class Solution:
    def singleNumber(self, nums: list[int]) -> list[int]:
        xor_res=0
        for num in nums:
            xor_res^=num
        mask=xor_res&(-xor_res)
        group1=0
        group2=0
        for num in nums:
            if num&mask:
                group1^=num
            else:
                group2^=num
        return [group1,group2]