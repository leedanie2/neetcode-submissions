class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cur = 0
        window = set()
        res = cur
        for i, letter in enumerate(s):
            while letter in window:
                res = max(cur, res)
                window.remove(s[i-cur])
                cur -= 1
            window.add(letter)
            cur += 1
        return max(res, cur)