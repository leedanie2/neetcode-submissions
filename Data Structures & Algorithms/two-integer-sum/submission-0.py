class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, num in enumerate(nums):
            if num not in seen:
                seen[target - num] = i
            else:
                return [seen[num], i]