class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        window = set()
        for num in nums[:k]: # check within first window
            if num in window:
                return True
            else:
                window.add(num)
        for i in range(len(nums) - k):
            if nums[i+k] in window:
                return True
            else:
                window.add(nums[i+k])
            window.remove(nums[i])
        return False