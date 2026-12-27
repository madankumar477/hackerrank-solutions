# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/reverse-a-linked-list/problem?isFullScreen=true
# Problem     Reverse a linked list
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-27, 06:48 p.m.
# ──────────────────────────────────────────────────



#
# Complete the 'reverse' function below.
#
# The function is expected to return an INTEGER_SINGLY_LINKED_LIST.
# The function accepts INTEGER_SINGLY_LINKED_LIST llist as parameter.
#

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#

def reverse(llist):
    prev = None
    while llist:
        nxt = llist.next   # save it before changing the link
        llist.next = prev
        prev = llist
        llist = nxt
    return prev

