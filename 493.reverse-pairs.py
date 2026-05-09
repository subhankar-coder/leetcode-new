from typing import List
from bisect import bisect_right

class Solution:
    def reversePairs(self, nums: List[int]) -> int:
        count=0
        def reversePairsHelper(start,end):
            nonlocal count
            if start==end:
                return [nums[start]]
            mid = start+((end-start)>>1)
            
            left = reversePairsHelper(start,mid)
            right = reversePairsHelper(mid+1,end)
            m,n = len(left),len(right)
            j=0
            for i in range(n):
                while j < n and left[i] > 2 * right[j]:
                    j += 1
#                 idx = bisect_right(left,2*right[j])
                count += m-idx
            print("left right count",left,right,count)
            i=j=0
           
            merged_list = []
            while i<m or j<n:
               if j>=n or (i<m and left[i]<=right[j]):
                   merged_list.append(left[i]); i+=1
               else:
                   merged_list.append(right[j]); j+=1
            
            return merged_list
        print(reversePairsHelper(0,len(nums)-1))
        return count
                        
        
if __name__ == "__main__":
    solution = Solution()
    print(solution.reversePairs([2,4,3,5,1]))