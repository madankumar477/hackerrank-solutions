# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/maximum-element/problem?isFullScreen=true
# Problem     Maximum Element
# Difficulty  Easy
# Subdomain   Stacks
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-29, 11:15 p.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'getMax' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts STRING_ARRAY operations as parameter.
#

def getMax(operations):
    stack = []   # each entry keeps the max so far
    res = []
    for op in operations:
        if op[0] == '1':
            x = int(op.split()[1])
            stack.append(max(x, stack[-1]) if stack else x)
        elif op[0] == '2':
            stack.pop()
        else:
            res.append(stack[-1])
    return res

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    ops = []

    for _ in range(n):
        ops_item = input()
        ops.append(ops_item)

    res = getMax(ops)

    fptr.write('\n'.join(map(str, res)))
    fptr.write('\n')

    fptr.close()
