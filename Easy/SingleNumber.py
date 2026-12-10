class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        nums.sort()
        numsMap={}
        for i in nums:
            if i in numsMap.keys():
                numsMap[i] = numsMap[i] + 1
            else:
                numsMap[i] = 1
        for key, value in zip(numsMap.keys(), numsMap.values()):
            if value == 1:
                return key
