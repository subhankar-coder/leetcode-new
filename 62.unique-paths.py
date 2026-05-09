from functools import lru_cache
from itertools import product
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
    	# APPROACH 1 & 2:

    	# dp=[[-1]*n for _ in range(m)]
    	# def uniquePathsHelper(r,c):
    	# 	if r >=m or c >= n:
    	# 		return 0
    	# 	if r==m-1 and c==n-1:
    	# 		return 1
    	# 	if dp[r][c]!=-1:
    	# 		return dp[r][c]
    	# 	unique_paths= uniquePathsHelper(r+1,c)+uniquePathsHelper(r,c+1)
    	# 	dp[r][c]=unique_paths
    	# 	return unique_paths
    	# return uniquePathsHelper(0,0)

    	# APPROACH 3:

    	dp = [[1]*n if i==0 else [1]+[0]*(n-1) for i in range(m)]
    	for i,j in product(range(1,m),range(1,n)):
    		dp[i][j] = dp[i-1][j]+dp[i][j-1]
    	return dp[m-1][n-1] 
    	
if __name__ == '__main__':
	solution = Solution()
	print(solution.uniquePaths(m=3,n=2))

"""
	APPROACH 1 - Recursion:
		we can try to explore all the path from the top-left corner to bottom-right.
		using recursion to go down and side , if we reach the destination will recurse back and explore other options.
	
	APPROACH 2 - Memorization:
		with the recursion we can have a 2d dp space where we store the number of paths found
		for the row and col r,c and store them if we see same r,c in future can return the data
	
	APPROACH 3 - Tabulation:
		we can use tabulation approach also where for each grid cell will try to see how many way to reach that specific cell.
		so lets say i have to reach a cell the way to reach is is either from left or from top ( as we can move to only right / down)
		so the sum of the cell up and left will be the total way for the current cell , the value of the first row and col will be 1 cause only 1 way to reach those col / row.
		the answer will be the value of the cell dp[m-1][n-1]
"""