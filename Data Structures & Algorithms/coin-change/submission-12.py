class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()

        needed = [float('inf')] * (amount + 1)
        needed[0] = 0

        for am in range(1, amount + 1):
            for c in coins:
                if c > am:
                    break
                needed[am] = min(needed[am], needed[am - c] + 1)
            
        print(needed)
        return needed[amount] if needed[amount] != float('inf') else -1