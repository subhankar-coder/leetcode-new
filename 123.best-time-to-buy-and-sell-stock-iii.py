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
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        buy1,sell1,buy2,sell2 = [0]*n,[0]*n,[0]*n,[0]*n
        buy1[0]=-prices[0]
        buy2[0]=-prices[0]
        for i in range(1,n):
            buy1[i]=max(buy1[i-1],-prices[i])
            sell1[i]= max(sell1[i-1],buy1[i-1]+prices[i])
            buy2[i]= max(buy2[i-1],sell1[i-1]-prices[i])
            sell2[i]= max(sell2[i-1],buy2[i-1]+prices[i])
        # print(sell1,sell2)
        return max(sell1[n-1],sell2[n-1])
# @leet end

if __name__ == '__main__':
    solution = Solution()
    print(solution.maxProfit([3,3,5,0,0,3,1,4]))


"""

buy1 ----- sell1  ----- buy2 ---- sell2

state[buy1] -> either buy a stock or continue with the existing stock
state[sell1] -> either continue with the prev state(dont sell) or sell it
state[buy2] -> if sell1 is done then can buy or can continue
state[sell2] -> if buy2 either contiue or sell

buy1[i] = either the prev state or if we see less valued stock can buy it max(buy1[i-1],sell[i-1]-prices[i])

sell1[i] = either the prev state or if see a profit can sell it max(sell1[i],buy[i-1]+prices[i])

buy2[i] = either the previous buy2 state or if we see a profit after buying the second stock with the first sell profit max(buy2[i-1],sell1[i-1]-prices[i])

sell2[i] = either the previous sell2 state or if we see a profit in selling 2nd stock book it max(sell2[i-1],buy2[i-1]+prices[i])
"""
