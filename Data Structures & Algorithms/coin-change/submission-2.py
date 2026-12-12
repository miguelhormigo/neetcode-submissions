class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        cache = {}
        
        def dfs(left):
            if left == 0:
                return 0
            if left in cache:
                return cache[left]
            
            res = float('inf')
            for coin in coins:
                if coin <= left:
                    res = min(res, 1 + dfs(left - coin))
            
            cache[left] = res
            return cache[left]
        
        res = dfs(amount)
        return res if res < float('inf') else -1