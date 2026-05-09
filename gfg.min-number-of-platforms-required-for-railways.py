import heapq
from collections import deque
class Solution:
    def minPlatform(self,arr,dep):

        # Approach 1: gready based approach
        
        # arr.sort();dep.sort()
        # max_platform,platform,i,j=float("-inf"),0,0,0
        # n = len(arr)
        # while i < n or j <n:
        #     # print(i,j)
        #     if j>=n or (i<n and j<n and arr[i] <= dep[j]):
        #         i+=1
        #         platform+=1
        #         max_platform = max(max_platform,platform)
        #     else:
        #         platform-=1
        #         j+=1
        # return max_platform

        #Approach 2:  heapq based solution 

        events = sorted(zip(arr,dep))
        heap=[]
        max_platforms=0

        for arrival,departure in events:
            while heap and heap[0]< arrival:
                heapq.heappop(heap)
            heapq.heappush(heap,departure)
            max_platforms = max(max_platforms,len(heap))
        return max_platforms
        
        
if __name__ == "__main__":
    solution = Solution()
    print(solution.minPlatform([900, 940, 950, 1100, 1500, 1800],[910, 1200, 1120, 1130, 1900, 2000]))
