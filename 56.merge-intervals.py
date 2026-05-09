from typing import List

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: (x[0],x[1]))
        result=[intervals[0]]
        for i in range(1,len(intervals)):
            if result[-1][0]<=intervals[i][0] <= result[-1][1]>=intervals[i][1]:
                continue
            elif result[-1][0] <= intervals[i][0] <= result[-1][1] < intervals[i][1]:
                result[-1][1] = intervals[i][1]
            else:
                result.append(intervals[i])
            # print(result)
        return result
    
if __name__ == "__main__":
    solution = Solution()
    print(solution.merge([[1,3],[2,6],[8,10],[15,18]]))
