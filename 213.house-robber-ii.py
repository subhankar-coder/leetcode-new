# @leet imports start
from string import *
from re import *
from datetime import *
from collections import *
from heapq import *
from bisect import *
from copy import *
from math import *
from random import *
from statistics import *
from itertools import *
from functools import *
from operator import *
from io import *
from sys import *
from json import *
from builtins import *
import string
import re
import datetime
import collections
import heapq
import bisect
import copy
import math
import random
import statistics
import itertools
import functools
import operator
import io
import sys
import json
from typing import *
# @leet imports end

# @leet start
class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n==1:
            return nums[0]
        if n == 2:
            return max(nums[0],nums[1])
        if n == 3:
            return max(nums[0],nums[1],nums[2])
        dp1,dp2 = [0]*(n-1),[0]*(n-1)

        dp1[0],dp1[1] = nums[0],nums[1] # from 1 - (n-1)
        dp2[0],dp2[1] = nums[1],nums[2] # from 2 - n

        for i in range(2,n-1):
            print("i",i-3,nums[i])
            dp1[i] = nums[i]+  (max(dp1[i-3],dp1[i-2]) if i-3 >=0 else dp1[i-2])
            dp2[i] = nums[i+1]+ (max(dp2[i-3],dp2[i-2]) if i-3 >=0 else dp2[i-2]) 
            print(dp1,dp2)
        return max(dp1[n-2],dp2[n-2],dp1[n-3],dp2[n-3])
# @leet end

if __name__ == '__main__':
    solution = Solution()
    print(solution.rob([200,3,140,20,10]))


"""
this question is more like the "house robber" only change is that now last and the first house is connected
creating a cyclic array.

[1,2,3,1]

now we can either rob house [1-(n-1)] or [2-n] , the max profit in them is the answer.

so, we will use two dp to calculate this

dp1 = [1,2,_,_] -> [1,2,4,_]
dp2 = [_,2,3,_] -> [_,2,3,3]


"""