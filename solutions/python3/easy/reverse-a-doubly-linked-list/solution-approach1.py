# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/reverse-a-doubly-linked-list/problem?isFullScreen=true
# Problem     Reverse a doubly linked list
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-27, 06:57 p.m.
# ──────────────────────────────────────────────────



#
# Complete the 'reverse' function below.
#
# The function is expected to return an INTEGER_DOUBLY_LINKED_LIST.
# The function accepts INTEGER_DOUBLY_LINKED_LIST llist as parameter.
#

#
# For your reference:
#
# DoublyLinkedListNode:
#     int data
#     DoublyLinkedListNode next
#     DoublyLinkedListNode prev
#
#

def reverse(llist):
    head = llist
    while llist:
        llist.next, llist.prev = llist.prev, llist.next
        head = llist
        llist = llist.prev   # prev is the old next
    return head

