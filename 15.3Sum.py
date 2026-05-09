from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result,n = [],len(nums)
        for i in range(n):
            if i>0 and nums[i] == nums[i-1]:
                continue
            start,end =  i+1,n-1
            while start < end:
                sm = nums[i]+nums[start]+ nums[end]
                if sm >0:
                    end-=1
                elif sm <0:
                    start+=1
                else:
                    result.append([nums[i],nums[start],nums[end]])
                    start+=1
                    end-=1
                    while start<end and nums[start] == nums[start-1]:
                        start+=1

                    while start < end and nums[end] == nums[end+1]:
                        end-=1
                    
        return result
        
if __name__ == "__main__":
    solution = Solution()
    print(solution.threeSum([-1,0,1,2,-1,-4]))
