class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        inserted = False
        a, b = newInterval

        for s, e in intervals:
            if inserted:
                res.append([s, e])
            else:
                # check for overlapping
                if s <= a <= e or a <= s <= b:
                    # if overlaps, merge
                    a, b = min(a, s), max(b, e)
                # if does not overlap, check if it goes before or after
                elif e < a:
                    # if it goes before, insert interval
                    res.append([s, e])
                else:
                    # if it goes after, insert new, set inserted to True and insert interval
                    res.append([a, b])
                    inserted = True
                    res.append([s, e])
        
        if not inserted:
            res.append([a, b])

        return res