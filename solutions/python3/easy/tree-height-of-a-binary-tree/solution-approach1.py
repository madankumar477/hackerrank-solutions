# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/tree-height-of-a-binary-tree/problem?isFullScreen=true
# Problem     Tree: Height of a Binary Tree
# Difficulty  Easy
# Subdomain   Trees
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-28, 06:17 p.m.
# ──────────────────────────────────────────────────



# Enter your code here. Read input from STDIN. Print output to STDOUT
'''
class Node:
      def __init__(self,info): 
          self.info = info  
          self.left = None  
          self.right = None 
           

       // this is a node of the tree , which contains info as data, left , right
'''
def height(root):
    # height is counted in edges, so an empty tree is -1
    if not root:
        return -1
    return 1 + max(height(root.left), height(root.right))

