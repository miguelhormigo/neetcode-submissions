class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        memo = {}

        def dfs(i, cur_sum):
            if i == len(nums):
                if cur_sum == target:
                    return 1
                return 0
            
            key = (i, cur_sum)

            if key in memo:
                return memo[key]
            
            memo[key] = dfs(i + 1, cur_sum + nums[i]) + dfs(i + 1, cur_sum - nums[i])
            return memo[key]
        
        return dfs(0, 0)