class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        def count_pals(i, j):
            r = 0
            while i >= 0 and j < len(s) and s[i] == s[j]:
                r += 1
                i -= 1
                j += 1
            return r

        for i in range(len(s)):
            res += count_pals(i, i)
            res += count_pals(i, i + 1)
        return res