class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # 9 1 2 4 2 3 3 4 5 7
        # 1 1 2 3 2c3 3 4u5 6

        # 9 1 3 5 7 2 2 4 6 9
        # 1 1 2 3 4 

        memo = [1] * len(nums)

        for i in range(len(nums) - 1, -1, -1):
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    memo[i] = max(memo[i], 1 + memo[j])
        
        return max(memo)