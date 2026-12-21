class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        cur_max = cur_min = 1

        for n in nums:
            prev_max = cur_max
            cur_max = max(cur_max * n, n, cur_min * n)
            cur_min = min(cur_min * n, n, prev_max * n)
            res = max(res, cur_max)
        
        return res