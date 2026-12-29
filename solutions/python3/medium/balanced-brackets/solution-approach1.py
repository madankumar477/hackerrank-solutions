# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/balanced-brackets/problem?isFullScreen=true
# Problem     Balanced Brackets
# Difficulty  Medium
# Subdomain   Stacks
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-29, 11:16 p.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'isBalanced' function below.
#
# The function is expected to return a STRING.
# The function accepts STRING s as parameter.
#

def isBalanced(s):
    pairs = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return 'NO'
        else:
            stack.append(ch)
    return 'NO' if stack else 'YES'

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        s = input()

        result = isBalanced(s)

        fptr.write(result + '\n')

    fptr.close()
