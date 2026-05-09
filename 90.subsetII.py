from typing import List


class Solution:
#     def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
#         result = [[]]
#         n = len(nums)
#         nums.sort()
#         def subsetsWithDupHelper(index, current_list):
#             for i in range(index+1,n):
#                 new_list = current_list+[nums[i]]
#                 if new_list not in result:
#                     result.append(new_list)
#                     subsetsWithDupHelper(i,current_list+[nums[i]])
#         
#         subsetsWithDupHelper(-1,[])
#         return result
   
     def subsetsWithDup(self,nums:List[int]) -> List[List[int]]:
         result =[[]]
         current_list = []
         n = len(nums)
         nums.sort()
         def subsetsWithDupHelper(index):
             for i in range(index,n):
                 if i>index and nums[i]==nums[i-1]:
                     continue
                 current_list.append(nums[i])
                 result.append(current_list[:])
                 subsetsWithDupHelper(i+1)
                 current_list.pop()
         subsetsWithDupHelper(0)
         return result


if __name__ == "__main__":
    solution = Solution()
    print(solution.subsetsWithDup([1,2,2]))
    