from typing import List

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        for i,row in enumerate(zip(*matrix)):
            matrix[i] = list(row[::-1])
        print(matrix)
if __name__ == "__main__":
    solution = Solution()
    solution.rotate([[1,2,3],[4,5,6],[7,8,9]])

"""
    In this solution just have taken the transpose of the matrix and reversed the row direction to get 90 deg rotation. 

"""
