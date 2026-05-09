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
    def maxProfit(self, prices: List[int], fee: int) -> int:
        buy,sell = -(prices[0]+fee),0
        for price in prices:
            buy = max(buy,sell-(price+fee))
            sell = max(sell,buy+price)
        return sell
# @leet end

if __name__ == '__main__':
    solution = Solution()
    print(solution.maxProfit(prices = [1,3,2,8,4,9], fee = 2))

"""
this is same as the buying and selling stock II.
only change in here is we have to add a processing fee while buying

"""