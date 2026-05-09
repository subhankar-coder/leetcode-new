from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majority_ele = nums[0]
        vote_count = 1
        for i in range(1, len(nums)):
        	if majority_ele == nums[i]:
        		vote_count+=1
        	else:
        		vote_count-=1
        		if vote_count==0:
        			majority_ele=nums[i]
        			vote_count=1
        return majority_ele

if __name__ == '__main__':
	solution = Solution()
	print(solution.majorityElement([2,2,1,1,1,2,2]))

"""
This can be solved using moore's voting algorithm.

we will take the first ele as the majority ele and voting count as 1.

will traverse the array if the current ele is same as the majority element then increase the vote by 1

if not then decrease the vote by 1. if vote becomes 0 then choose a new majority element.

after traversing the array the last survived majority element is the potential majority element.

but it does not gurantee that it will be the majority element so in the second pass count if the 
element we have choosen has frequency at least (n/2+1) if not then will return -1.
"""