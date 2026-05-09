class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n,curr_start,res,map =len(s),0,0,{}
        for i in range (n):
             if s[i] in map and map[s[i]] >= curr_start:
                 res = max(res,i-curr_start)
#                 print(i,curr_start,res)
                 curr_start=map[s[i]]+1
             map[s[i]]=i
        return max(res,n-curr_start)
     
if __name__ == "__main__":
    solution = Solution()
    print(solution.lengthOfLongestSubstring("aabaab!bb"))

"""
    abcabcbb
    
    a -> b -> c [a:0,b:1,c:2]
    b -> c -> a [a:3,b:1,c:2]
    c -> a -> b [a:3,b:4,c:2]
    a -> b -> c [a:3,b:4,c:5]
    c -> b [ a:3,b:6,c:5]

"""