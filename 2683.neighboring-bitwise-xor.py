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
    def doesValidArrayExist(self, derived: List[int]) -> bool:
        return reduce(xor,derived) == 0
# @leet end

if __name__ == '__main__':
    solution = Solution()
    print(solution.doesValidArrayExist([1,1,0]))
    
"""
from the real array the we have used every element twice for the xor so using associtaive property we can say that if we do the xor of the current arrays elements every element of the original array will come twice so if the xor is 0 it means that every element for present twice in the original array

"""