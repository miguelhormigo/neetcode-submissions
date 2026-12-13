class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        inserted = False
        a, b = newInterval

        for s, e in intervals:
            if inserted:
                res.append([s, e])
            else:
                if s <= a <= e or a <= s <= b:
                    a, b = min(a, s), max(b, e)
                elif e < a:
                    res.append([s, e])
                else:
                    res.append([a, b])
                    inserted = True
                    res.append([s, e])
        
        if not inserted:
            res.append([a, b])

        return res