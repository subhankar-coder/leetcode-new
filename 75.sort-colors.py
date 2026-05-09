from typing import List


class Solution:
    def sortColors(self, nums: List[int]) -> None:
    	low,mid,hi = 0,0,len(nums)-1
    	while mid <= hi:
    		if nums[mid] == 0:
    			nums[mid],nums[low] = nums[low],nums[mid]
    			mid+=1
    			low+=1
    		elif nums[mid] == 1:
    			mid+=1
    		else:
    			nums[mid],nums[hi] = nums[hi],nums[mid]
    			hi-=1
    	print(nums)

if __name__ == "__main__":
	solution = Solution()
	print(solution.sortColors([2,0,2,1,1,0]))

"""
	[2,0,2,1,1,0]

	if mid ele is 0 then we should swap it with the low element ( as 0s should go to left) & 
	increament both the low and mid,
	if mid ele is 1 do nothing and just move mid pointer ( 1s should be in the mid only)
	if mid is 2 then swap it with the high element and decrease high pointer ( 2s goes at the end )

	by doing these we will part the array into four sections:
	1. nums[0..low-1] -> They all are zeros.
	2. nums[low..mid-1] -> They all are ones.
	3. nums[mid..high-1] -> They are the unprocessed ones we need to process them.
	4. nums[high..n-1] -> They all are zeros.
"""