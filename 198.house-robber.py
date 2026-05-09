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
        elif n==2:
            return max(nums[0],nums[1])
        dp = [0]*n
        dp[0],dp[1],dp[2] = nums[0],nums[1],nums[0]+nums[2]

        for i in range(3,n):
            dp[i] = nums[i]+max(dp[i-2],dp[i-3])
        return max(dp[n-1],dp[n-2])
# @leet end

if __name__ == '__main__':
    solution = Solution()

"""
nums = [2,7,9,3,1]

will use dynamic programming to solve this problem.

lets say i want to rob ith house (i>1) then i have to see what was the maximum profit earned by robbing till (i-2) or (i-3) house as (i-1) can not be taken what ever gives the max profit take that one in that way will build the bottom up dp.

so,

dp = [2,7,11, _, _ ] (first 3 position are set)
dp = [2,7,11,10,_] for ( 4th position take nums[3]+max(dp[1],dp[0]) = 10)
dp = [2,7,11,10,12] for ( 5th position take nums[4]+max(dp[2],dp[1])) = 12

answer is max(dp[n],dp[n-1])

"""
