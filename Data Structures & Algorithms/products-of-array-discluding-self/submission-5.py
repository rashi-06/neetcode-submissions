class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        zeroCount = 0
        prod = 1

        for num in nums:
            if num == 0:
                zeroCount += 1
            else :
                prod *= num
        
        if zeroCount > 1:
            return res

        for i,num in enumerate(nums):
            if zeroCount:
                res[i] = 0 if num else prod
            else:
                res[i] = prod//num

        return res
        
        