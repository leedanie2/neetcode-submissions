class Solution:
    def sums(self, nums: List[int]) -> int:
        res = [0]
        for num in nums:
            res.append(num + res[-1])
        return res

    def pivotIndex(self, nums: List[int]) -> int:
        p = self.sums(nums)
        for i in range(len(nums)):
            if p[i+1] == p[-1] - p[i]:
                return i
        return -1