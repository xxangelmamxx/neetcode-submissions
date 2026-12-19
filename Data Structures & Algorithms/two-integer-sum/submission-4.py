class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp = {}

        for i in range(len(nums)):
            temp[nums[i]] = i
        
        for x in range(len(nums)):
            if ((target - nums[x]) in temp) and (x != temp[target - nums[x]]):
                return [x, temp[target - nums[x]]]
        
