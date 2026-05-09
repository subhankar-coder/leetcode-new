from typing import List

class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        start=count = 0
        n = len(nums)
        while start < n and nums[start] ==0:
            start+=1
        one_starting=start
        while start < n:
            if nums[start]==0:
                count = max(count,start-one_starting)
                while start < n and nums[start]==0:
                    start+=1
                one_starting = start
            else:
                start+=1
        return max(count, n-one_starting)



if __name__ == "__main__":
    solution = Solution()
    print(solution.findMaxConsecutiveOnes([1,1,0,1,1,1]))
