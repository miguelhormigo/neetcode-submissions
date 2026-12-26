class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        target = sum(nums) // 2

        memo = [False] * (target + 1)
        memo[0] = True
        # nums.sort()
        
        for n in nums:
            for t in range(target, -1, -1):
                if memo[t] and (t + n) <= target:
                    memo[t + n] = True
        
        return memo[target]