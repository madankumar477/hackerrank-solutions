# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/tree-level-order-traversal/problem?isFullScreen=true
# Problem     Tree: Level Order Traversal
# Difficulty  Easy
# Subdomain   Trees
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-28, 06:18 p.m.
# ──────────────────────────────────────────────────



"""
Node is defined as
self.left (the left child of the node)
self.right (the right child of the node)
self.info (the value of the node)
"""
def levelOrder(root):
    level = [root]
    while level:
        below = []
        for node in level:
            print(node.info, end=' ')
            if node.left:
                below.append(node.left)
            if node.right:
                below.append(node.right)
        level = below

