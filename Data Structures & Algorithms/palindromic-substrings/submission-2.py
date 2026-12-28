class Solution:
    def countSubstrings(self, s: str) -> int:
        def is_pal(i, j):
            if i < 0 or j >= len(s) or s[i] != s[j]:
                return 0
            
            return 1 + is_pal(i - 1, j + 1)

        res = 0
        for i in range(len(s)):
            res += is_pal(i, i)
            res += is_pal(i, i + 1)
        return res