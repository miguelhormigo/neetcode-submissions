class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = {'': True}
        for word in wordDict:
            cache[word] = True

        def dfs(word):
            if word in cache:
                if cache[word] == True:
                    return True
                return False
            
            for i in range(1, len(word)):
                if dfs(word[:i]) and dfs(word[i:]):
                    return True

            cache[word] = False
            return False
        
        return dfs(s)