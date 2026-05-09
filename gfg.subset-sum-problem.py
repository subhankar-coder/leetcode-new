from itertools import accumulate


class Solution:
   def isSubsetSum (self, arr, sum):
       n = len(arr)
       dp = [[-1]*(n+1) for _ in range(sum+1)]
#        print(dp)
       def isSubsetSumHelper(arr,index,sum):
           if sum ==0:
               return True
           if  sum <0 or index >= n:
               return False
           if dp[sum][index]!=-1:
               return dp[sum][index]
           dp[sum][index]= isSubsetSumHelper(arr,index+1,sum-arr[index]) or isSubsetSumHelper(arr,index+1,sum)
           return dp[sum][index]
       return isSubsetSumHelper(arr,0,sum)
      

if __name__ == "__main__":
    solution = Solution()
    print(solution.isSubsetSum([3, 34, 4, 12, 5, 2], 9))