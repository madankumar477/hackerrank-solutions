# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/queue-using-two-stacks/problem?isFullScreen=true
# Problem     Queue using Two Stacks
# Difficulty  Medium
# Subdomain   Queues
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-30, 03:11 p.m.
# ──────────────────────────────────────────────────

inbox = []
outbox = []
for _ in range(int(input())):
    q = input().split()
    if q[0] == '1':
        inbox.append(q[1])
        continue
    # only refill when empty, this keeps the order right
    if not outbox:
        while inbox:
            outbox.append(inbox.pop())
    if q[0] == '2':
        outbox.pop()
    else:
        print(outbox[-1])
