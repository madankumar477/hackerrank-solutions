# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/tree-inorder-traversal/problem?isFullScreen=true
# Problem     Tree: Inorder Traversal
# Difficulty  Easy
# Subdomain   Trees
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-28, 06:16 p.m.
# ──────────────────────────────────────────────────



"""
Node is defined as
self.left (the left child of the node)
self.right (the right child of the node)
self.info (the value of the node)
"""
def inOrder(root):
    if not root:
        return
    inOrder(root.left)
    print(root.info, end=' ')
    inOrder(root.right)

