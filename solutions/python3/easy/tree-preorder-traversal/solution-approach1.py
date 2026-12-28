# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/tree-preorder-traversal/problem?isFullScreen=true
# Problem     Tree: Preorder Traversal
# Difficulty  Easy
# Subdomain   Trees
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-28, 06:15 p.m.
# ──────────────────────────────────────────────────



"""
Node is defined as
self.left (the left child of the node)
self.right (the right child of the node)
self.info (the value of the node)
"""
def preOrder(root):
    if not root:
        return
    print(root.info, end=' ')
    preOrder(root.left)
    preOrder(root.right)

