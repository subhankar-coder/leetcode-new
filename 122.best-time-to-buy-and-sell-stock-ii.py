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
        hold,non_holding = [0]*n,[0]*n
        hold[0],non_holding[0] = -prices[0],0
        for i in range(1,n):
            hold[i]=max(hold[i-1],non_holding[i-1]-prices[i])
            non_holding[i]= max(non_holding[i-1], hold[i-1]+prices[i])
        return non_holding[n-1]
# @leet end

if __name__ == '__main__':
    solution = Solution()
    print(solution.maxProfit([7,6,4,3,1]))

"""
hold -----  not holding
             buy
non-holding ------> holding

     sell
hold ---- > non holding


hold[i] = either i am carrying the buy / adding a new buy after last sell ( hold[i] = max(hold[i-1], non-hold[i-1]-prices[i]))
non holding = either i am carrying the sell / doing one sell after last buy ( non-holding[i] = max( non-holding[i-1], non-holding[i-1]+prices[i]))


"""
