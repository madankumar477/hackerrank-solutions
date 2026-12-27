# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/find-the-merge-point-of-two-joined-linked-lists/problem?isFullScreen=true
# Problem     Find Merge Point of Two Lists
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-27, 06:55 p.m.
# ──────────────────────────────────────────────────



# Complete the findMergeNode function below.

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#
def findMergeNode(head1, head2):
    a, b = head1, head2
    # after switching lists both have walked the same distance
    while a is not b:
        a = a.next if a else head2
        b = b.next if b else head1
    return a.data

