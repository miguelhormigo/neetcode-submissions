class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        memo = [[None] * 2 for _ in range(len(nums))]

        def dfs(i, flag):
            if i >= len(nums) or (flag and i == len(nums) - 1):
                return 0
            if memo[i][flag] != None:
                return memo[i][flag]
            
            memo[i][flag] = max(dfs(i + 1, False if i == 0 else flag), nums[i] + max(dfs(i + 2, flag), dfs(i + 3, flag)))
            return memo[i][flag]
        
        return dfs(0, True)