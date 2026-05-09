#!/usr/bin/env python3
from typing import List

class Solution:
	def solveNQueens(self, n: int) -> List[List[str]]:
		grid = [["."]*n for _ in range(n)]
		result = []
		def isSafe(row , col) -> bool:
#			print(row,col)
			if row<0 or row>=n or col<0 or col >=n:
				return False 
			# row wise
			for i in range(0, n):
				if i == col:
					continue
				if grid[row][i]=="Q":
					return False
			
			#col wise
			for i in range(0,n):
				if i == row:
					continue
				if grid[i][col]=="Q":
					return False
			
			#left up diagonal
			r,c = row-1,col-1
			while 0<=r and 0<=c:
				if grid[r][c]=="Q":
					return False
				r-=1;c-=1
				
			#right up diagonal
			r,c = row-1,col+1
			while 0<=r and c<n:
				if grid[r][c]=="Q":
					return False
				r-=1;c+=1
			
			#left down diagonal
			r,c = row+1,col-1
			while 0<=c and r<n:
				if grid[r][c]=="Q":
					return False
				r+=1;c-=1
			
			#right down diagonal
			r,c = row+1,col+1
			while r<n and c<n:
				if grid[r][c]=="Q":
					return False
				r+=1;c+=1
			return True
		def solveRecursive(row):
#			print(grid)
#			print("row",row)
			for col in range(0, n, 1):
#				print("row col",row,col,grid)
				if isSafe(row, col):
					grid[row][col] = "Q"
					if row==n-1:
						result.append(["".join(row) for row in grid])
						grid[row][col]="."
						continue
					solveRecursive(row+1)
					grid[row][col]="."
		solveRecursive(0)
		return result
			


if __name__ == "__main__":
	solution = Solution()
	print(solution.solveNQueens(4))

"""
	|	|q	|	|	|
	|	|	|	|q	|
	|q	|	|	|	|
	|	|	|q	|	|
	
"""