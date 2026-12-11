class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prod = 1
        zcnt = 0
        res = [0 for x in range(len(nums))]

        for i in range(len(nums)):
            if nums[i] != 0:
                prod = prod * nums[i]
            else:
                zcnt = zcnt + 1

        for j in range(len(nums)):
            if (prod != 0) and (zcnt == 0):
                res[j] = prod // nums[j]
            elif (nums[j] == 0) and (zcnt == 1):
                res[j] = prod

        return res
