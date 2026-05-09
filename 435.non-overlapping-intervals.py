from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: (x[1],x[0]))
#         print(intervals)
        current_end,n,non_overlap_count = intervals[0][1],len(intervals),1
        for i in range(1,n):
            if intervals[i][0] >= current_end:
                non_overlap_count +=1
                current_end = intervals[i][1]
        return non_overlap_count



if __name__ == "__main__":
    solution = Solution()
    print(solution.eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]))
