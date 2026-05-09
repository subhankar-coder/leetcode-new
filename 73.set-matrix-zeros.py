from typing import List

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        # row_zeros = {i for i,row in enumerate(matrix) if 0 in row}
        # col_zeros = {i for i,col in enumerate(zip(*matrix)) if 0 in col}
#
        # for i in range(len(matrix)):
        #     for j in range(len(matrix[0])):
        #         if i in row_zeros or j in col_zeros:
        #             matrix[i][j]=0
        r0=c0=False
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                    if matrix[i][j] ==0:

                        if i ==0:
                            r0=True
                        else:
                            matrix[i][0]=0

                        if j ==0:
                                c0=True
                        else:
                            matrix[0][j]=0
        print(matrix)
        for i in range(1,len(matrix)):
                for j in range(1,len(matrix[0])):
                    if matrix[i][0]==0 or matrix[0][j] ==0:
                        matrix[i][j]=0
        if r0:
            for j in range(len(matrix[0])):
                matrix[0][j]=0
        if c0:
                for i in range(len(matrix)):
                    matrix[i][0]=0
        print(matrix)
if __name__ == "__main__":
    solution = Solution()
    solution.setZeroes([[0,1,2,0],[3,4,5,2],[1,3,1,5]])

"""
        1 1 1
        1 0 1
        1 1 1

space O(m+n) ->

use two array row_zero and col_zero , traverse the array and if zero mark the row_zero[i] and col_zero[i] = True.
in the second pass if the row_zero[r] or col_zero[c] == True then mark that cell matrix[r][c]=0

space O(1) ->

traverse the matrix if we found a zero will mark the jth col first row and ith row first col for that i ,j to zero
i.e matrix[i][0] =0 and matrix[0][j]=0.

also we have to keep two pointer r0 = True if matrix[0][j] ==0, c0 = True if matrix[i][0]

in the second pass will traverse form (1,1 m-1,n-1) if the we see that the first row or first col for that index has 0 (i.e matrix[r][0]==0 or matrix[0][c]==0 then matrix[r][c]==0)

now we are left with first row and first col , if the r0 is 0 then set the first row to 0 similarly if the
c0=0 then set the first col to 0
"""