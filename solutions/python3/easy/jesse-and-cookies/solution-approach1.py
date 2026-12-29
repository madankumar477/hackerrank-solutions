# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/jesse-and-cookies/problem?isFullScreen=true
# Problem     Jesse and Cookies
# Difficulty  Easy
# Subdomain   Heap
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-29, 11:15 p.m.
# ──────────────────────────────────────────────────

#!/bin/python3

import heapq
import math
import os
import random
import re
import sys

#
# Complete the 'cookies' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER k
#  2. INTEGER_ARRAY A
#

def cookies(k, A):
    heapq.heapify(A)
    count = 0
    while A[0] < k:
        if len(A) == 1:
            return -1
        a = heapq.heappop(A)
        b = heapq.heappop(A)
        heapq.heappush(A, a + 2 * b)
        count += 1
    return count

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    A = list(map(int, input().rstrip().split()))

    result = cookies(k, A)

    fptr.write(str(result) + '\n')

    fptr.close()
