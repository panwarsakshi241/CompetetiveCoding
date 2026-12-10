# Boyer-Moore Voting Algorithm
# The algorithm
# Keep two variables: candidate and count (starting at 0).
# For each element x:
# If count == 0, set candidate = x.
# If x == candidate, do count += 1.
# Otherwise, do count -= 1.

# At the end, candidate will be the majority element.

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = 0
        candidate = None
        for num in nums:
            if count == 0:
                candidate = num
            count += (1 if num == candidate else -1)
        return candidate
