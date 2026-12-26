class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        longest = [1] * n

        for i in range(n):
            for j in range(i - 1, -1, -1):
                if nums[i] > nums[j]:
                    longest[i] = max(longest[i], 1 + longest[j])
        
        return max(longest)