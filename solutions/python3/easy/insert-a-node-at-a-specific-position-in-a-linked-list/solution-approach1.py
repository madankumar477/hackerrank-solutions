# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/insert-a-node-at-a-specific-position-in-a-linked-list/problem?isFullScreen=true
# Problem     Insert a node at a specific position in a linked list
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-25, 02:35 p.m.
# ──────────────────────────────────────────────────



#
# Complete the 'insertNodeAtPosition' function below.
#
# The function is expected to return an INTEGER_SINGLY_LINKED_LIST.
# The function accepts following parameters:
#  1. INTEGER_SINGLY_LINKED_LIST llist
#  2. INTEGER data
#  3. INTEGER position
#

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#

def insertNodeAtPosition(llist, data, position):
    node = SinglyLinkedListNode(data)
    if position == 0:
        node.next = llist
        return node
    cur = llist
    # stop at the node just before the position
    for _ in range(position - 1):
        cur = cur.next
    node.next = cur.next
    cur.next = node
    return llist

