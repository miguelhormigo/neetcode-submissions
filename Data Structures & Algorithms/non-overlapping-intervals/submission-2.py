class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()

        removed = 0

        a, b = intervals[0]
        for c, d in intervals[1:]:
            if a < d and b > c:
                if d < b:
                    a, b = c, d
                removed += 1
            else:
                a, b = c, d
        
        return removed