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
        buy = -prices[0]
        sell = 0
        for i in range(1,len(prices)):
            buy = max(buy,-prices[i])
            sell = max(sell,buy+prices[i])
        return sell   
                                 
                                
# @leet end

if __name__ == '__main__':
    solution = Solution()
    print(solution.maxProfit([7,6,4,3,1]))