class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        N = len(nums)
        longest = [1] * len(nums)

        for i in range(N - 2, -1, -1):            
            for j in range(i + 1, N):
                if nums[i] < nums[j]:
                    longest[i] = max(longest[i], 1 + longest[j])
        
        return max(longest)