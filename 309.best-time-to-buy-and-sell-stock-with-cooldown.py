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
        hold,cool,non_holding = [0]*n, [0]*n, [0]*n
        hold[0],cool[0],non_holding[0] = -prices[0],float("-inf"),0

        for i in range(1,n):
            hold[i]=max(hold[i-1],non_holding[i-1]-prices[i])
            cool[i] = hold[i]+prices[i]
            non_holding[i]= max(non_holding[i-1],cool[i-1])
        return max(non_holding[n-1],cool[n-1])
# @leet end

if __name__ == '__main__':
    solution = Solution()
"""
1 , 2 ,3 ,0, 2

hold   ------- not hold
    \           /
     \         /
         cool

        sell
s[hold] ----> s[cool] = i have sold one when i hold it yesterday.

        rest one day
s[cool] -----------> s[non holding] = i have to wait for 1 day

                buy
s[non holding] ----------->s[hold] = i have to buy a stock



hold[i] = continue the previous day hold / buy one when you are in non holding state yesterday ( max(hold[i-1],non_hold[i-1]-prices[i])

cool[i] = i had a stock yesterday i will sell it and go to cool state(hold[i-1]+prices[i])

non_holding[i] = either i was in a non_holding state yesterday or was in a cool state yesterday ( max(non_holding[i-1],cool[i-1]))

"""

