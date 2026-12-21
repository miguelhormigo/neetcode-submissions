class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # 5 -1 2 3 1  5  -1 5  nums
        # 5  4 6 9 10 15 14 19 cursums
        # 0  1-2-4 -5-10 -9 -14 diff
        # 1  1 0 2 3   4  5   6   res

        prefix_sum = defaultdict(int)
        prefix_sum[0] = 1

        res = cur_sum = 0

        for i, num in enumerate(nums):
            cur_sum += num
            res += prefix_sum[cur_sum - k]
            prefix_sum[cur_sum] += 1

        return res