from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        sum = nums[0]
        max_sum = float("-inf")
        for i in range(1,len(nums)):
        	sum = max(sum+nums[i],nums[i])
        	max_sum = max(max_sum,sum)
        return max_sum

if __name__ == '__main__':
	solution = Solution()
	print(solution.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))