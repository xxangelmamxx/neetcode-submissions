class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1

        for i in range(len(numbers)):
            temp = numbers[l] + numbers[r]
            if temp == target:
                return [l+1,r+1]
            elif temp > target:
                r = r - 1
            elif temp < target:
                l = l + 1