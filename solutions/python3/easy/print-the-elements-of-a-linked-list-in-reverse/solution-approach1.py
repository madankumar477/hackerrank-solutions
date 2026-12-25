# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/print-the-elements-of-a-linked-list-in-reverse/problem?isFullScreen=true
# Problem     Print in Reverse
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-25, 02:36 p.m.
# ──────────────────────────────────────────────────



#
# Complete the 'reversePrint' function below.
#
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

def reversePrint(llist):
    # recursion can hit the limit on long lists, so use a stack
    stack = []
    while llist:
        stack.append(llist.data)
        llist = llist.next
    while stack:
        print(stack.pop())

