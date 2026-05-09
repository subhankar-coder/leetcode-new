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
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        number1,number2,key = 0,0,1
        while l1!=None:
          number1 = number1+ l1.val*key
          # print("number1", number1)
          key*=10
          l1=l1.next
        key=1
        while l2 !=None:
          number2 = number2 + l2.val*key
          key*=10
          l2=l2.next

        s = number1+number2
        # print(s)
        head = start = ListNode()
        while s>0:
          s,r = divmod(s,10)
          head.val=r
          head.next=ListNode() if s!=0 else None
          head = head.next
        return start
# @leet end

if __name__ == '__main__':
    solution = Solution()
    l1 = ListNode(2,ListNode(4,ListNode(3)))
    l2 = ListNode(5,ListNode(6,ListNode(4)))
    head = solution.addTwoNumbers(l1,l2)
    while head!=None:
        print(head.val)
        head=head.next
