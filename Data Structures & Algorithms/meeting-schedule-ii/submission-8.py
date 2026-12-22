"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted([i.start for i in intervals])
        ends = sorted([i.end for i in intervals])
        
        res = count = 0
        start = end = 0

        while start < len(starts):
            if starts[start] < ends[end]:
                start += 1
                count += 1
                res = max(res, count)
            else:
                end += 1
                count -= 1
            
        return res