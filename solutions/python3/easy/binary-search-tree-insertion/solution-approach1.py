# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/binary-search-tree-insertion/problem?isFullScreen=true
# Problem     Binary Search Tree : Insertion
# Difficulty  Easy
# Subdomain   Trees
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-29, 11:11 p.m.
# ──────────────────────────────────────────────────



#Node is defined as
#self.left (the left child of the node)
#self.right (the right child of the node)
#self.info (the value of the node)

    def insert(self, val):
        if self.root is None:
            self.root = Node(val)
            return
        cur = self.root
        while True:
            if val < cur.info:
                if cur.left is None:
                    cur.left = Node(val)
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = Node(val)
                    return
                cur = cur.right

