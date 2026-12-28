class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)
        while left < right:
            cur = (left + right) // 2
            if nums[cur] < target:
                left = cur + 1
            else:
                right = cur

        return left