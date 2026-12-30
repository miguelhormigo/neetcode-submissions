class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = [intervals[0]]

        for start, end in intervals[1:]:
            res_s, res_e = res[-1]
            if start <= res_e:
                res[-1] = [min(start, res_s), max(end, res_e)]
            else:
                res.append([start, end])
        
        return res