# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/compare-two-linked-lists/problem?isFullScreen=true
# Problem     Compare two linked lists
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-27, 06:49 p.m.
# ──────────────────────────────────────────────────



# Complete the compare_lists function below.

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#
def compare_lists(llist1, llist2):
    while llist1 and llist2:
        if llist1.data != llist2.data:
            return 0
        llist1 = llist1.next
        llist2 = llist2.next
    # equal only if both ended together
    return 1 if llist1 is None and llist2 is None else 0

