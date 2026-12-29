# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/tree-top-view/problem?isFullScreen=true
# Problem     Tree : Top View
# Difficulty  Easy
# Subdomain   Trees
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-29, 11:10 p.m.
# ──────────────────────────────────────────────────



"""
Node is defined as
self.left (the left child of the node)
self.right (the right child of the node)
self.info (the value of the node)
"""
def topView(root):
    # first node seen in each column, going level by level
    seen = {}
    queue = [(root, 0)]
    for node, col in queue:
        if col not in seen:
            seen[col] = node.info
        if node.left:
            queue.append((node.left, col - 1))
        if node.right:
            queue.append((node.right, col + 1))
    print(*[seen[c] for c in sorted(seen)])

