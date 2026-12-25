# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/delete-a-node-from-a-linked-list/problem?isFullScreen=true
# Problem     Delete a Node
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-25, 02:35 p.m.
# ──────────────────────────────────────────────────



#
# Complete the 'deleteNode' function below.
#
# The function is expected to return an INTEGER_SINGLY_LINKED_LIST.
# The function accepts following parameters:
#  1. INTEGER_SINGLY_LINKED_LIST llist
#  2. INTEGER position
#

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#

def deleteNode(llist, position):
    if position == 0:
        return llist.next
    cur = llist
    for _ in range(position - 1):
        cur = cur.next
    cur.next = cur.next.next   # skip over the deleted node
    return llist

