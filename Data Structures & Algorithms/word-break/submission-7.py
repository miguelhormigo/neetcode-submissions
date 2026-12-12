class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {len(s): True}

        def dfs(i):
            if i in memo:
                return memo[i]
            
            for word in wordDict:
                if len(word) <= len(s) - i and s[i: i + len(word)] == word and dfs(i + len(word)):
                    memo[i] = True
                    return True
            memo[i] = False
            return False
        
        return dfs(0)