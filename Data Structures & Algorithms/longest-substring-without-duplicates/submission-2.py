class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # WHEN WINDOW IS VALID MOVE R, WHEN INVALID MOVE L
        charSet = set()
        l = 0 
        res = 0 

        for r in range(len(s)):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            res = max(res, r - l + 1)
        return res