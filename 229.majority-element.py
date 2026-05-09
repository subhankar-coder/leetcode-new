from typing import List

class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n=len(nums)
        if n == 1:
            return nums
        ele1,ele2,freq1,freq2 = -1,-1,0,0
        for i in range(len(nums)):
            if ele1 == nums[i]:
                freq1+=1
            elif ele2 == nums[i]:
                freq2+=1
            elif freq1==0:
                ele1=nums[i]
                freq1=1
            elif freq2==0:
                ele2=nums[i]
                freq2=1
            else:
                freq1-=1
                freq2-=1
                
        result,freq1,freq2 = [],0,0
        for num in nums:
            if ele1==num:
                freq1+=1
            elif ele2 == num:
                freq2+=1
        if freq1 > n/3:
            result.append(ele1)
        if freq2 > n/3:
            result.append(ele2)
        return result

if __name__ == "__main__":
    solution = Solution()
    print(solution.majorityElement([3,3,4]))
"""
    we can do this using moore's voting algorithm.
    there can be atmost 2 element in the array that has frequencey more than n/3
    so will try to track two elements ele1 , ele2  and there frequescy using ele1_freq, ele2_freq using moore's voting algorithm.
     If any of the ele becomes 0 will change the element.
     
     after we get the elements will try to see if the elements are actually present n/3 times, if yes will return the elements.
"""