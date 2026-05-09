from typing import List

class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        result = [[1]]
        for i in range(1,numRows):
        	current=[1]
        	# print("i",i)
        	for j in range(1,i+1):
        		# print("j",j)
        		if j==i:
        			current.append(1)
        		else:
        			current.append(result[-1][j]+result[-1][j-1])
        	result.append(current)
        	# print(result)
        return result

if __name__ == '__main__':
	solution = Solution()
	print(solution.generate(5))