from typing import List
import bisect

class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        # Binary Serach Approach
        g.sort()
        s.sort()
        count,last_found,s_len=0,0,len(s)
        for greed in g:
            suitable_greed = bisect.bisect_left(s,greed,last_found,s_len)         
            if suitable_greed < s_len:
                count+=1
                last_found = suitable_greed+1
        return count
        
        # Two Pointer Approach
        g.sort();s.sort()
        count,s_len,g_len,s_start,g_start = 0, len(s),len(g),0,0
        while g_start < g_len and s_start < s_len:
            if g[g_start] <= s[s_start]:
                g_start+=1;count+=1
            s_start+=1
        return count
        

if __name__ == "__main__":
    g,s = [1,2],[1,2,3]         
    solution = Solution()
    print(solution.findContentChildren(g,s))