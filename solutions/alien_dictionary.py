"""
LC 269 — Alien Dictionary   ·  Topological sort
===============================================

A new alien language uses lowercase English letters, but in an UNKNOWN order.
You are given `words`, a list of words **sorted lexicographically by the rules
of this alien language** (NOT normal English order).

Return a string of the unique letters sorted in the alien order. If no valid
order exists, return "". If several are valid, return any one.

--------------------------------------------------------------------------------
Example 1:
    Input:  words = ["wrt", "wrf", "er", "ett", "rftt"]
    Output: "wertf"

Example 2:
    Input:  words = ["z", "x"]
    Output: "zx"

Example 3 (contradiction -> impossible):
    Input:  words = ["z", "x", "z"]
    Output: ""

Example 4 (the nasty prefix case):
    Input:  words = ["abc", "ab"]
    Output: ""      # a longer word cannot come BEFORE its own prefix

--------------------------------------------------------------------------------
Constraints:
    1 <= words.length <= 100
    1 <= words[i].length <= 100
    words[i] consists of only lowercase English letters.

--------------------------------------------------------------------------------
Recognition checklist:
    A. Why is this a topological sort at all? What plays the role of the
       "nodes," and what is the "before" relation?
    B. Given two ADJACENT words, how do you extract an edge? Which character
       pair, and which direction does the arrow point?
    C. What's the trap in Example 4 — when do two adjacent words mean
       "impossible" rather than "an edge"?
    D. Engine + cycle handling + complexity.
--------------------------------------------------------------------------------
"""
from typing import List


def alienOrder(words: List[str]) -> str:

    order = []
    WHITE, GRAY, BLACK = 0, 1, 2
    adj = {c: set() for w in words for c in w}
    colors = {c: WHITE for w in words for c in w}

    for w1, w2 in zip(words, words[1:]):
        diff = False
        for c1, c2 in zip(w1, w2):
            if c1 != c2:
                adj[c1].add(c2)
                diff = True
                break
        if not diff and len(w1) > len(w2):
            return ''
    def dfs(node):
        colors[node] = GRAY

        for nei in adj[node]:
            if colors[nei] == GRAY:
                return False
            if colors[nei] == BLACK:
                continue
            else:
                if not dfs(nei):
                    return False

        colors[node] = BLACK
        order.append(node)
        return True

    for c in adj.keys():
        if colors[c] == WHITE and not dfs(c):
            return ''
    order.reverse()

    return ''.join(order)


# ---- quick local checks ------------------------------------------------------
if __name__ == "__main__":
    def valid(order, words):
        # order must be a permutation of all letters seen, respecting every
        # adjacent-word constraint.
        letters = set(c for w in words for c in w)
        if set(order) != letters or len(order) != len(letters):
            return False
        pos = {c: i for i, c in enumerate(order)}
        for a, b in zip(words, words[1:]):
            for ca, cb in zip(a, b):
                if ca != cb:
                    if pos[ca] >= pos[cb]:
                        return False
                    break
            else:
                if len(a) > len(b):   # b is a prefix of a -> invalid input
                    return False
        return True

    assert valid(alienOrder(["wrt", "wrf", "er", "ett", "rftt"]), ["wrt", "wrf", "er", "ett", "rftt"])
    assert valid(alienOrder(["z", "x"]), ["z", "x"])
    assert alienOrder(["z", "x", "z"]) == ""
    assert alienOrder(["abc", "ab"]) == ""
    assert valid(alienOrder(["ac", "ab", "zc", "zb"]), ["ac", "ab", "zc", "zb"])
    print("all passed")
