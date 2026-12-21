class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        counter = defaultdict(int)
        maxf = 0
        i = 0

        for j in range(len(s)):
            counter[s[j]] += 1
            maxf = max(maxf, counter[s[j]])

            while (j + 1 - i) - maxf > k:
                counter[s[i]] -= 1
                i += 1
                maxf = max(maxf, counter[s[j]])
            
            res = max(res, (j + 1 - i))
        
        return res