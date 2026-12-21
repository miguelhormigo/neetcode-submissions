class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum = defaultdict(int)
        prefix_sum[0] = 1

        res = cur_sum = 0

        for i, num in enumerate(nums):
            cur_sum += num
            res += prefix_sum[cur_sum - k]
            prefix_sum[cur_sum] += 1

        return res