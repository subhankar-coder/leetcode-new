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
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices)
        profits = list(accumulate([price*indicate for price,indicate in zip(prices,strategy)]))
        prefix_prices = list(accumulate(prices))
        res = profits[-1]
        for i in range(k-1,n):
            left_boundary_value = profits[i-k] if i-k >=0 else 0
            right_boundary_value = profits[-1]-profits[i]
            dynamic_value = prefix_prices[i]-prefix_prices[i-k//2]
            res = max(res, left_boundary_value+right_boundary_value+dynamic_value) 
        return res
# @leet end

if __name__ == '__main__':
    solution = Solution()
    print(solution.maxProfit(prices = [5,4,3], strategy = [1,1,0], k = 2))


"""
    prices ->   [4,2,8]  
    strategy -> [-1,0,1]
    k -> 2

    difference_array ->  [-4,-4,4] 
                      -> [0,2,10] when strategy = [0,1,1]

    
                      
"""