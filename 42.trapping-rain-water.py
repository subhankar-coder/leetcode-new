from typing import List

class Solution:
    def trap(self, height: List[int]) -> int:
        stack,profit = [],0
        for i,ele in enumerate(height):
            if stack and height[stack[-1]] < ele:
                while stack and height[stack[-1]] < ele:
                    bottom = height[stack.pop()]
                    if not stack:
                        break
                    left = stack[-1]
                    profit += ((i-left-1)*(min(ele,height[left])-bottom))
            stack.append(i)
        return profit

if __name__ == "__main__":
    solution = Solution()
    print(solution.trap([0,1,0,2,1,0,1,3,2,1,2,1]))    
    

"""
       Here we have to calculate the water filled horizontal layer by layer      
"""
