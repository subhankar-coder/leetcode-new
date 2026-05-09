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
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        buy=[-prices[0]]*k
        sell=[0]*k
        for i in range(1,n):
            for j in range(k-1,-1,-1):
                sell[j]=max(sell[j],buy[j]+prices[i])
                buy[j]=max(buy[j],(sell[j-1] if j >0 else 0)-prices[i])
        return sell[k-1]
# @leet end

if __name__ == '__main__':
    solution = Solution()
