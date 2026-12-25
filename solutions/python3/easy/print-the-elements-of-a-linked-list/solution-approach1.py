# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/print-the-elements-of-a-linked-list/problem?isFullScreen=true
# Problem     Print the Elements of a Linked List
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-25, 02:34 p.m.
# ──────────────────────────────────────────────────



# Complete the printLinkedList function below.

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#
def printLinkedList(head):
    while head:
        print(head.data)
        head = head.next

