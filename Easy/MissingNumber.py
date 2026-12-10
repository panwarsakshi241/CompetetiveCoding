class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums.sort()
        s=0
        for i in range(len(nums)):
            if s != nums[i]:
                return s
            s=s+1
        return s 