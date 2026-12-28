# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/tree-postorder-traversal/problem?isFullScreen=true
# Problem     Tree: Postorder Traversal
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
def postOrder(root):
    if not root:
        return
    postOrder(root.left)
    postOrder(root.right)
    print(root.info, end=' ')

