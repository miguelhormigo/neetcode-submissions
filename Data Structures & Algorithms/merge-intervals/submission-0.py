class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()

        res = []

        i = 0
        while i < len(intervals):
            a, b = intervals[i]

            j = i + 1
            while j < len(intervals):
                print(i, j)

                c, d = intervals[j]

                if a <= d and b >= c:
                    # if overlaps, continue
                    a, b = min(a, c), max(b, d)
                    j += 1
                else:
                    break
            
            res.append([a, b])
            i = j
        
        return res