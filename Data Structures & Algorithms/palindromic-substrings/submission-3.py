class Solution:
    def countSubstrings(self, s: str) -> int:
        def is_pal(i, j):
            r = 0
            while i >= 0 and j < len(s) and s[i] == s[j]:
                r += 1
                i -= 1
                j += 1
            return r

        res = 0
        for i in range(len(s)):
            res += is_pal(i, i)
            res += is_pal(i, i + 1)
        return res