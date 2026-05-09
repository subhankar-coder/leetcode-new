from typing import List
from functools import reduce

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # max_range=10**5
        # bits_array = [0]*((max_range>>5)+1)
        # for num in nums:
        #     idx = num >> 5
        #     shift_bit = num & 31
        #     mask = 1<< shift_bit
        #
        #     if bits_array[idx] & mask:
        #         return num
        #     :else:
        #         bits_array[idx] |= mask
        # return 0
        
        # APPROACH 2:

        # start,end,result = 1,len(nums)-1,-1
        # while start <= end:
        #     # print(start,end,start+((end-start)>>1)
        #     mid =  start+((end-start)>>1)
        #     count = reduce(lambda cnt,ele: cnt+1 if ele<=mid else cnt,nums,0)
        #     print(start,mid,end,count)
        #     if count > mid:
        #         result=mid
        #         end = mid-1
        #     else:
        #         start = mid+1
        #
        # return result
        
        # APPROACH 3:

        hare=tortoise=0
        while True:
            hare = nums[nums[hare]]
            tortoise = nums[tortoise]
            if hare == tortoise:
                break
        tortoise=0
        while tortoise!=hare:
            hare=nums[hare]
            tortoise=nums[tortoise]
        return hare



if __name__ == "__main__":
    solution = Solution()
    print(solution.findDuplicate([1,3,4,2,2]))

"""
APPROACH 1:
   
    BITS ARRAY:
    
    in this approach we will have a bits array where each bit will represent our elements.

    if we consider 32 bits integer then we can say we will need 

    (max_range >> 5 +1) size of array to store ( max_range >> 5 eq max_range // 32, +1 is for being safe)

    now we can hover over the nums array and for each number we face will try to check if that number already exists to do that have to perform below steps:

    1. try to see in which bucket this number sits that we can do by num >> 5 

    2. mask the number with 31 to see which bit we need to see in the bucket. num & 31 will give 0-31 and we can set that bit
    
    next will check if for that bucket is that position is already set if no will set that bit. if yes will return that number as that is duplicate

    why 31?
    31 represents 32 bit range 0-31
    31 binary representation - 000011111

    so if we do any num & 31 its equivalent of num % 32

    example:
      00100101  (37)
      & 00011111  (31)
      ----------
      00000101  (Result is 5)
    
    TC: O(n)

APPROACH 2:
    BINARY SEARCH:
      
      in the binary search approach we will try to pick a value in between 1-n and try to see the count of the element smaller than equals to current selected value.

      then will count how many element is smaller than equals current mid.

      two possibility:
          1. total count is greater than mid , means for sure the element is in between 1-mid
          2. total count is less than equals mid , means element is in mid+1 - n.
        
      as the total number of elements are n+1 and only one number has duplicate so if any number is present more than once then total elements less than equals to that number will come more than that number lets say [1,2,2,3,4] , total element 5, <=2 preset 3 times, [1,2,3,3,4,5,6] total element 7 , <=3 present 
      4 times.

      like this we will narrow down the mid and be left with the duplicate element.

      TC: O(nlogn)

APPROACH 3:
     FLOYD WARSHALL ALGO:
        according to the floyd-warshall algo we will have hare and tortoise where hare moves twice fast of tortoise.

        so we will hover over all the indexs like nums[nums[hare]] and nums[tortoise].

        if there is a duplicate it will create a loop and in that loop hare and tortoise will meet lets say at d distance from cycle head.

        lets say
        L= distance of the cycle entry point from array start.
        C= cycle length
        d= distance 

        we can prove L = n.C -d 

        we try to find the d in the first pass.

        now if we start the tortoise from the 0 again and move both in the same pace then by the time tortoise move to L , hare would have completed same n.C-d distance from the meeting point.

        and it compeletes (n-1) cycles so they must meet after tortoise compeletes
        L distance from array start to cycle head.
   
"""
