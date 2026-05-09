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
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [0]*(amount+1)
        dp[0]=1
        for coin in coins:
            for i in range(coin,amount+1):
                dp[i] += dp[i-coin]
        return dp[amount]
# @leet end

if __name__ == '__main__':
    solution = Solution()
    print(solution.change(5,[1,2,5]))

"""
coins - [1,2,5],amount - 5

1 - | 1 | 1 | 1 | 1 | 1 | 1 |
2 - | 1 | 1 | 2 | 2 | 3 | 3 |
5 - | 1 | 1 | 2 | 2 | 3 | 4 |


"""
