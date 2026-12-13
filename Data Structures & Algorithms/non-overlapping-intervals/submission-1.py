class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # [[0,4],[1,2],[2,4],[1,4]]
        intervals.sort()

        removed = 0

        a, b = intervals[0]
        for c, d in intervals[1:]:
            if a < d and b > c:
                # remove the one with end bigger
                if d < b:
                    a, b = c, d
                removed += 1
            else:
                a, b = c, d
        
        return removed