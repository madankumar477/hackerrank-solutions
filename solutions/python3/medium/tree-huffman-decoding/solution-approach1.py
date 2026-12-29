# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/tree-huffman-decoding/problem?isFullScreen=true
# Problem     Tree: Huffman Decoding 
# Difficulty  Medium
# Subdomain   Trees
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-29, 11:12 p.m.
# ──────────────────────────────────────────────────



"""class Node:
    def __init__(self, freq,data):
        self.freq= freq
        self.data=data
        self.left = None
        self.right = None
"""        

# Enter your code here. Read input from STDIN. Print output to STDOUT
def decodeHuff(root, s):
    res = ''
    cur = root
    for bit in s:
        if cur.left or cur.right:
            cur = cur.left if bit == '0' else cur.right
        # reached a letter, start again from the top
        if not cur.left and not cur.right:
            res += cur.data
            cur = root
    print(res)

