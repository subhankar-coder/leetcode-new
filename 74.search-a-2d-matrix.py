from typing import List
from bisect import bisect_left

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m,n = len(matrix),len(matrix[0])
        start,end = 0,m-1
        while start<=end:
            mid = start+((end-start)>>1)
              
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                index = bisect_left(matrix[mid],target)
                # print("bisect index", index, matrix[mid][index])
                if matrix[mid][index] == target:
                    # print(mid,index)
                    return True
                else:
                    return False
            elif target < matrix[mid][0]:
                end=mid-1
            else:
                start=mid+1
        return False 

if __name__ == "__main__":
    solution = Solution()
    print(solution.searchMatrix([[1,3,5,7],[10,11,16,20],[23,30,34,60]],3))

"""

    In this problem we have to use double binary serach.
    Will do binary serch first to get the row number.

     if we see that the target is less than the 0th col then the target is in the above side of the matrix so will go up.
     if we see that the target is more than the nth col of the target then it will be present in the lower side of the matrix.
     if 0th col <= target <= nth col then the number might be in the current array so will do the second binary search on the 
     current array and if we get the target in the array will send True else will send False.

    And i got left out in DE-SHAW due to this problem such an idiot.
"""