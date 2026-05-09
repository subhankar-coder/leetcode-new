from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        # results = set()
        # current_list=[]
        # n=len(candidates)
        # def combinationSumHelper(sum):
        #    if sum == 0:
        #        results.add(tuple(sorted(current_list)))
        #        return
        #    if sum < 0:
        #        return
        #    for ele in candidates:
        #        current_list.append(ele)
        #        combinationSumHelper(sum-ele)
        #        current_list.pop()
        # combinationSumHelper(target)
        # return [[x for x in result] for result in results]
        results, array = [], []
        n = len(candidates)
        def combinationSumHelper(index,sum):
            # if index >=n:
                # return
            # print("candidates of index",index, "val", candidates[index],"sum",sum,"array",array)
            if sum == target:
               results.append(array[:])
               return
            
            if sum > target: 
               return
            
            for i in range(index,n):
                array.append(candidates[i])   
                combinationSumHelper(i,sum+candidates[i])
                array.pop()
                # if i+1 <n:
                #     print("in if condition")
                #     combinationSumHelper(i+1,sum+candidates[i+1],array+[candidates[i+1]])
        
        combinationSumHelper(0,0)    
        return results
    
if __name__ == "__main__":
    solution = Solution()
    print(solution.combinationSum([2, 3, 6, 7], 7))

"""
     2 , 3, 6, 7
     2 -> 2 -> 2 -> 2 -> 2
     2 -> .......... 2 -> 3
"""
