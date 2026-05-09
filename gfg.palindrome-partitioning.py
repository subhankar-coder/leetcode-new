from functools import lru_cache
class Solution:
   # Recursive solution

	# @lru_cache()
	# def palPartition(self, s):
	# 	table = []
	# 	if len(s) <=1 or self.isPalindrome(s):
	# 		return 0
	# 	else:
	# 		res = float("inf")
	# 		for i in range(0,len(s)-1):
	# 			# print(s,i,s[:i+1],s[i+1:])
	# 			curr = 1+self.palPartition(s[:i+1])+self.palPartition(s[i+1:])
	# 			# print("curr",curr)
	# 			res = min(res,curr)
	# 		# print("res")
	# 		return res
	# def isPalindrome(self,s)-> bool:
	# 	i,j = 0,len(s)-1
	# 	while i<=j:
	# 		if s[i]!=s[j]:
	# 			return False
	# 		i+=1;j-=1
	# 	return True

   # Recursive solution with lru_cache

	# def palPartition(self,s):
	#   n = len(s)
	#   dp = [[False]*n for _ in range(n)]
	#   for i in range(n):
	#    dp[i][i]=True
	#   for l in range(2,n+1):
	# 		for i in range(0,n-l+1):
	# 			dp[i][i+l-1]= (s[i] == s[i+l-1] and (l==2 or dp[i+1][i+l-2]))
	# 	@lru_cache(maxsize=None)
	# 	def palPartitionHelper(i,j):
	# 		# print(i,j)
	# 		if dp[i][j]:
	# 			# print("in return")
	# 			return 0
	# 		res = float("inf")
	# 		for k in range(i+1,j+1):
	# 			curr = 1+palPartitionHelper(i,k-1)+palPartitionHelper(k,j)
	# 			# print("curr",curr)
	# 			res = min(res,curr)
	# 		return res
  	# 	return palPartitionHelper(0,n-1)

  	# 2D Tabular Solution

  	# def minCut(self, s: str) -> int:
  	# 	n = len(s)
  	# 	isPalindrome = [[False]*n for _ in range(n)]
  	# 	dp = [[0]*n for _ in range(n)]

  	# 	for i in range(n):
  	# 		isPalindrome[i][i] = True
  	# 	for l in range(2,n+1):
  	# 		for i in range(0,n-l+1):
  	# 			if l ==2 and s[i]==s[i+1]:
  	# 				isPalindrome[i][i+1] = True
  	# 			else:
  	# 				isPalindrome[i][i+l-1] = s[i]==s[i+l-1] and isPalindrome[i+1][i+l-2]

  	# 	for l in range(2,n+1):
  	# 		for i in range(0,n-l+1):
  	# 			 if not isPalindrome[i][i+l-1]:
  	# 			 	 dp[i][i+l-1] = min(dp[i][k]+dp[k+1][i+l-1]+1 for k in range(i,i+l-1))
  	# 	print(dp)
  	# 	return dp[0][-1]

  	#1D Tabular Solution
    def minCut(self, s: str) -> int:
        n = len(s)
        isPalindrome = [[False]*n for _ in range(n)]
        cuts = list(range(n))
        for i in range(n):
        	isPalindrome[i][i] = True
        for i in range(n):
            isPalindrome[i][i] = True
        for l in range(2,n+1):
            for i in range(0,n-l+1):
               if l ==2 and s[i]==s[i+1]:
                   isPalindrome[i][i+1] = True
               else:
                   isPalindrome[i][i+l-1] = s[i]==s[i+l-1] and isPalindrome[i+1][i+l-2]
		
        return 0
if __name__ == '__main__':
	solution = Solution()
	print(solution.minCut("adabdcaebdcebdcacaaaadbbcadabcbeabaadcbcaaddebdbddcbdacdbbaedbdaaecabdceddccbdeeddccdaabbabbdedaaabcdadbdabeacbeadbaddcbaacdbabcccbaceedbcccedbeecbccaecadccbdbdccbcbaacccbddcccbaedbacdbcaccdcaadcbaebebcceabbdcdeaabdbabadeaaaaedbdbcebcbddebccacacddebecabccbbdcbecbaeedcdacdcbdbebbacddddaabaedabbaaabaddcdaadcccdeebcabacdadbaacdccbeceddeebbbdbaaaaabaeecccaebdeabddacbedededebdebabdbcbdcbadbeeceecdcdbbdcbdbeeebcdcabdeeacabdeaedebbcaacdadaecbccbededceceabdcabdeabbcdecdedadcaebaababeedcaacdbdacbccdbcece"))


"""
		 	g  e  e k
       g
       e
       e
       k

"""
