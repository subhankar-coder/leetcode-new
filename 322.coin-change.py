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
    def coinChange(self, coins: List[int], amount: int) -> int:
        # coins.sort()
        # @lru_cache(maxsize=None)
        # def coinChangeHelper(selected_coin_idx,remaining_amount):
        #     if remaining_amount ==0:
        #         return 0
        #     print('remaining_amount',remaining_amount)
        #     best= float("inf")
        #     for i in range(selected_coin_idx,-1,-1):
        #         print("current coinChange",coins[i])
        #         if remaining_amount >= coins[i]:
        #             print("current coin", coins[selected_coin_idx] )
        #             next =coinChangeHelper(i,remaining_amount-coins[i])
        #             if next!=-1:
        #                 best = min(best, 1+next)
        #     return best if best!=float("inf") else -1
        # return coinChangeHelper(len(coins)-1,amount)
        dp=[float("inf")]*(amount+1)
        dp[0]=0
        for i in range(1,amount+1):
            for coin in coins:
                 if i >= coin:
                    dp[i] = min(dp[i],1+dp[i-coin])
        # print(dp)
        return dp[amount] if dp[amount]!=float("inf") else -1



# @leet end

if __name__ == '__main__':
    solution = Solution()
    print(solution.coinChange([1,2,5],11))


"""
        11

    5       6
        5       1  -> 5  (-4)
                      2 (-1)

 """
