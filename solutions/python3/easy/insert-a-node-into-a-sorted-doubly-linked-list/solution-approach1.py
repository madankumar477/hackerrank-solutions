# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/insert-a-node-into-a-sorted-doubly-linked-list/problem?isFullScreen=true
# Problem     Inserting a Node Into a Sorted Doubly Linked List
# Difficulty  Easy
# Subdomain   Linked Lists
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-27, 06:56 p.m.
# ──────────────────────────────────────────────────



#
# Complete the 'sortedInsert' function below.
#
# The function is expected to return an INTEGER_DOUBLY_LINKED_LIST.
# The function accepts following parameters:
#  1. INTEGER_DOUBLY_LINKED_LIST llist
#  2. INTEGER data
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

def sortedInsert(llist, data):
    node = DoublyLinkedListNode(data)
    if llist is None:
        return node
    if data <= llist.data:
        node.next = llist
        llist.prev = node
        return node
    cur = llist
    while cur.next and cur.next.data < data:
        cur = cur.next
    # put it right after cur
    node.next = cur.next
    node.prev = cur
    if cur.next:
        cur.next.prev = node
    cur.next = node
    return llist

