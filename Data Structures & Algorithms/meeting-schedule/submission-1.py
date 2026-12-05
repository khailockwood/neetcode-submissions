"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        #condition for conflict: start of 2 is less than end of 1 and greater than start of 2, end of 1 is after start of 2 and less than end of 2
        #sort, check if start of next is before end of current

        sortedIntervals = sorted(intervals, key = lambda x: x.start)

        for i in range(len(sortedIntervals) - 1):
            curr = sortedIntervals[i]
            after = sortedIntervals[i + 1]

            if after.start < curr.end and after.start >= curr.start:
                return False
            if curr.end > after.start and curr.end <= after.end:
                return False

        return True