from typing import List
from copy import deepcopy
import bisect

class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """  
        # n,combined_list = len(nums),[]
        # def generateAllPermutations(used,temp_list):
        #     if len(temp_list) == n:
        #         print(temp_list)
        #         if temp_list not in combined_list:
        #             combined_list.append(temp_list)
        #         return 
        #
        #     for i,num in enumerate(nums):
        #         if i not in used:
        #             generateAllPermutations(used+[i],temp_list+[num])
        #
        # generateAllPermutations([],[])
        # print(combined_list) 
        # nums[:] = combined_list[(combined_list.index(cpy)+1)%len(combined_list)]
        # print(nums)

        n,pivot = len(nums),-1
        for i in range(n-2,-1,-1):
            if nums[i] < nums[i+1]:
                pivot=i
                break
        if pivot == -1:
            nums.reverse()
            return
        # print(pivot)
        
        start,end,result = pivot+1,n-1,n-1
        while start <= end:
           mid = start+(end-start)//2
           # print(nums[start],nums[mid],nums[end])
           if nums[mid] <= nums[pivot]:
                end=mid-1
           else:
               result=mid
               start=mid+1
        nums[pivot],nums[result] =nums[result],nums[pivot]
        # print(nums)
        nums[pivot+1:n] = nums[pivot+1:n][::-1]
        # print(nums)
        
if __name__ == '__main__':
    solution = Solution()
    print(solution.nextPermutation([1,1,5]))

"""
FIRST APPROACH:

1,2,3 -> 1,3,2

one way of solving is to do recursion to build the all permutations in lixographical order.

will start with the empty array

[_,_,_]

and will generate every possible unique sets with recursion and  backtracking and store them in an array.

example:

[1,_,_]
[1,2,_]
[1,2,3]
[1,_,_]
[1,3,_]
[1,3,2]
now the next permutation is the next of the current nums from the list.

SECOND APPROACH:

with careful observation we can see that for the next permutation we have to find the next number that will be the smallest possible number that is larger than the current one.

so we have to find out the least significat bit from where we can change to get the smallest possible large number.

we can traverse in the array from the end and find a place where nums[i] < nums[i+1].

will mark pivot = i.

This will be the place where we can change ( at the right other positions are already in desnding order so they are already in there highest possible arrangement).

now will find out the least possible larger value in the right that we can swap with pivot.

now we have the next greater number at the pivot position. in the right side we will reverse the order of the numbers to descending to obtain the least possible next greater number.
"""
