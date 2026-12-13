class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = [float('inf')] * (amount + 1)

        def dfs(cur, count):
            if cur > amount or memo[cur] <= count:
                return
            
            memo[cur] = count

            for coin in coins:
                dfs(cur + coin, count + 1)
        
        dfs(0, 0)

        return memo[amount] if memo[amount] < float('inf') else -1