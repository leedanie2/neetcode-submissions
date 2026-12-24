from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        scounts = Counter(s)
        tcounts = Counter(t)

        for key in scounts:
            if scounts[key] != tcounts[key]:
                return False
        return True