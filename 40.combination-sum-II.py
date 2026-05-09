from typing import List



class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        results,array = [], []
        n = len(candidates)

        def combinationSum2Helper(index,sum):
        	if sum > target:
        		return
        	if sum == target:
        		# if array not in results:
        		results.append(array[:])
        		return
        	for i in range(index,n):
        		if index <i and candidates[i-1] == candidates[i]:
        			continue
        		if candidates[i]+sum > target:
        			break
        		array.append(candidates[i])
        		combinationSum2Helper(i+1,sum+candidates[i])
        		array.pop()
        combinationSum2Helper(0,0)
        return results

if __name__ == '__main__':
	solution = Solution()
	print(solution.combinationSum2([10,1,2,7,6,1,5],8))