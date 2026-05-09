import math

class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n==0:
            return 1.000
        elif n==1:
            return x
        elif n == -1:
            return 1/x
        return self.myPow(x,math.ceil(n/2))* self.myPow(x,math.floor(n/2))
if __name__ == '__main__':
    solution = Solution()
    print(solution.myPow(2.100,3))

"""
This is a classic recursion problem , here we will divide and conqure , in each step will divide the power into two halves and will multiply their response.

"""