from typing import List


class Solution:
	def maximumProfit(self, prices: List[int], k: int) -> int:
		n = len(prices)
		MIN_INT = float("-inf")
		dp = [[MIN_INT]*3 for _ in range(k+1)]
		dp[0][0]=0
		for i in range(n):
			new_dp =[row[:] for row in dp]
			for j in range(1,k+1,1):
				new_dp[j][1] = max(dp[j][1],dp[j-1][0]-prices[i])
				new_dp[j][2] = max(dp[j][2],dp[j-1][0]+prices[i])
				new_dp[j][0] = max(dp[j][0],dp[j][1]+prices[i],dp[j][2]-prices[i])
			dp=new_dp
		print(dp)
		return max(row[0] for row in dp)
	
if __name__ == '__main__':
	solution = Solution()
	print(solution.maximumProfit([12,16,19,19,8,1,19,13,9],3))
"""
this problem is a bit different from its other varience, here we can do both the long and the short trading.
here we will be having 3 states.
1. neutral(dont own any stock) - way to reach this state either sell one long trade or buy one short trade
2. long(holding a long trade) -  way to reach this is either already have an existing long trade or from the neutral state buy an stock and reach the long state
3. short(holding a short trade) - way to reach this either already have an existing short trade or from the netural state sell an stock and reach the short state

so,lets have a dp to store the states dp[k][3]
initially we are in the netural state so dp[0][0]=0
for each day we will try to see if we can do a long trade(either buy or sell) or do a short trade(either buy or sell)
we will return the max of the neutral data which is nothing but the profit over k transactions
"""
	
