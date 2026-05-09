from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        insert,n,k=0,len(nums),1
        for i in range(len(nums)):
            if nums[i] != nums[insert]:
                insert+=1
                nums[insert] = nums[i]
                k+=1
        return k

if __name__ == "__main__":
    solution = Solution()
    print(solution.removeDuplicates([0,0,1,1,1,2,2,3,3,4]))
