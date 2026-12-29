# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/qheap1/problem?isFullScreen=true
# Problem     QHEAP1
# Difficulty  Easy
# Subdomain   Heap
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-29, 11:13 p.m.
# ──────────────────────────────────────────────────

import heapq

heap = []
alive = set()
for _ in range(int(input())):
    q = list(map(int, input().split()))
    if q[0] == 1:
        heapq.heappush(heap, q[1])
        alive.add(q[1])
    elif q[0] == 2:
        alive.discard(q[1])
    else:
        # throw away deleted ones only when they reach the top
        while heap[0] not in alive:
            heapq.heappop(heap)
        print(heap[0])
