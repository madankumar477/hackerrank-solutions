# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/is-binary-search-tree/problem?isFullScreen=true
# Problem     Is This a Binary Search Tree?
# Difficulty  Medium
# Subdomain   Trees
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-29, 11:13 p.m.
# ──────────────────────────────────────────────────



""" Node is defined as
class node:
  def __init__(self, data):
      self.data = data
      self.left = None
      self.right = None
"""
def check_binary_search_tree_(root):
    def ok(node, low, high):
        if not node:
            return True
        if not low < node.data < high:
            return False
        # limits get tighter as we go down
        return ok(node.left, low, node.data) and ok(node.right, node.data, high)

    return ok(root, float('-inf'), float('inf'))

