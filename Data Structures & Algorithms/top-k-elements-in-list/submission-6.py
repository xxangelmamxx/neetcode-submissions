class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        temp = {}
        out = [0 for x in range(k)]

        for i in range(len(nums)):
            temp[nums[i]] = 1 + temp.get(nums[i],0)

        for i in range(k):
            largest = max(temp, key = temp.get)
            out[i] = largest
            del temp[largest]

        return out
