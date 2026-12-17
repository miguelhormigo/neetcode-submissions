class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        
        memo = [float('inf')] * (amount + 1)
        memo[0] = 0

        for a in range(1, amount + 1):
            for c in coins:
                if c > a:
                    break
                memo[a] = min(memo[a], 1 + memo[a - c])
        
        return memo[amount] if memo[amount] != float('inf') else -1