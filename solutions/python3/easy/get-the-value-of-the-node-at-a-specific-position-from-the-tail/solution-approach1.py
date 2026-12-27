# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/get-the-value-of-the-node-at-a-specific-position-from-the-tail/problem?isFullScreen=true
# Problem     Get Node Value
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-27, 06:50 p.m.
# ──────────────────────────────────────────────────



#
# Complete the 'getNode' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_SINGLY_LINKED_LIST llist
#  2. INTEGER positionFromTail
#

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#

def getNode(llist, positionFromTail):
    slow = fast = llist
    # keep fast ahead by positionFromTail nodes
    for _ in range(positionFromTail):
        fast = fast.next
    while fast.next:
        fast = fast.next
        slow = slow.next
    return slow.data

