class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        res = float('inf')
        curLength = 0
        curSum = 0
        for i, num in enumerate(nums):
            curSum += num
            curLength += 1
            while curSum >= target:
                res = min(res, curLength)
                curLength -= 1
                curSum -= nums[i-curLength]

        if res == float('inf'):
            return 0
        return res