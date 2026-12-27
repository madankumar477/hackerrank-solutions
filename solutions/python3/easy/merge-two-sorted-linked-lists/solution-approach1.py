# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/merge-two-sorted-linked-lists/problem?isFullScreen=true
# Problem     Merge two sorted linked lists
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-27, 06:50 p.m.
# ──────────────────────────────────────────────────



# Complete the mergeLists function below.

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#
def mergeLists(head1, head2):
    dummy = SinglyLinkedListNode(0)
    cur = dummy
    while head1 and head2:
        if head1.data <= head2.data:
            cur.next = head1
            head1 = head1.next
        else:
            cur.next = head2
            head2 = head2.next
        cur = cur.next
    cur.next = head1 or head2   # attach whatever is left
    return dummy.next

