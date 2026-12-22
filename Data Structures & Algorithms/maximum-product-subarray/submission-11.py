class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = minprod = maxprod = nums[0]

        for n in nums[1:]:
            prevmin = minprod
            minprod = min(minprod * n, n, maxprod * n)
            maxprod = max(maxprod * n, n, prevmin * n)
            res = max(res, maxprod)
        
        return res