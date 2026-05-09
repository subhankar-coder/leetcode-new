from typing import List
import heapq

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
          if not nums: return 0
#         heapq.heapify(nums)
#         result,count,num = 1,1,heapq.heappop(nums)
#         while nums:
#             top = heapq.heappop(nums)
#             
#             if num == top:
#                 continue
#             elif num+1 == top:
#                 count+=1
#             else:
#                 result = max(result,count)
#                 count=1
#             num =top
#                 
#         return max(result,count)
          
#           result = 1
#           nums_set = set(nums)
#           for num in nums_set:
#               count=1
#               if num-1 not in nums_set:
#                   while num+1 in nums_set:
#                       count+=1
#                       num+=1
#               result = max(result,count)
#           return max(count,result)
          
         
          parents = {num:num for num in nums}
          size = {num:1 for num in nums}
          num_set = set(nums)
          
          def find(x):
              if parents[x]!=x:
                 parents[x]=find(parents[x])
              return parents[x]
          
          def union(x,y):
              parent_x,parent_y = find(x),find(y)
              if parent_x == parent_y:
                  return
              if size[parent_x] < size[parent_y]:
                  parent_x,parent_y = parent_y,parent_x
              parents[parent_y] = parent_x
              size[parent_x]+=size[parent_y]
          
          for num in nums:
              if num+1 in num_set:
                  union(num,num+1)
            
          return max(size[find(num)] for num in num_set)        
                
if __name__ == "__main__":
    sol = Solution()
    print(sol.longestConsecutive([100,4,200,1,3,2]))