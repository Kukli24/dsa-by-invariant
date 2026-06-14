"""
LC 210 — Course Schedule II  ·  DFS variant (reverse post-order + 3-color)
=========================================================================

Same problem as course_schedule_ii.py, but the OTHER engine.

Kahn's built the order from the FRONT by COUNTING indegrees (BFS, peel zeros).
DFS builds it from the BACK by FINISH ORDER (dive deep, append on finish, reverse).

THE TWO INVARIANTS (state them before coding):
    1. ORDER: a node is appended only AFTER everything that depends on it is
       already down  ->  raw append order is most-dependent -> least-dependent
       ->  REVERSE it to get start -> finish.
    2. CYCLE: 3 colors.
         WHITE = not visited
         GRAY  = visit in progress (on the current recursion path)
         BLACK = fully finished (appended)
       Hitting a GRAY node mid-search = back edge = CYCLE.
       Hitting a BLACK node = fine (diamond, two paths meeting).

Edge convention (same as before): prereq [a, b] => "b before a" => edge b -> a,
i.e. adjList[pre].append(crs).  Outgoing edge = "points to a dependent."

Complexity target: O(V + E).
"""
from typing import List


def findOrder(numCourses: int, prerequisites: List[List[int]]) -> List[int]:
    # Build adjacency: edge pre -> crs  (prerequisite points to its dependent).
    adjList = {i: [] for i in range(numCourses)}
    for crs, pre in prerequisites:
        adjList[pre].append(crs)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * numCourses
    order = []

    # dfs returns True if the subtree rooted at `node` is acyclic, False if a
    # cycle was found (so callers can bail out early).
    def dfs(node: int) -> bool:
        # 1. Mark `node` GRAY (it's now on the current path).
        color[node] = GRAY
        # 2. Walk neighbors:
        #      - if a neighbor is GRAY  -> cycle -> return False
        #      - if a neighbor is WHITE -> recurse; if that returns False, bail (False)
        #      - if a neighbor is BLACK -> skip (already safely done)
        for nei in adjList[node]:
            if color[nei] == GRAY:
                return False
            elif color[nei] == BLACK:
                continue
            else:
                if not dfs(nei):
                    return False

        # 3. Done exploring: mark BLACK and append `node`.
        color[node] = BLACK
        order.append(node)
        return True

    # Run DFS from every still-WHITE node. If any reports a cycle, return [].
    for x in range(numCourses):
        if color[x] == WHITE and not dfs(x):
            return []
    # `order` is most-dependent -> least. Reverse it into a valid order.
    order.reverse()
    return order


# ---- quick local checks ------------------------------------------------------
if __name__ == "__main__":
    def is_valid(order, n, prereqs):
        if len(order) != n or sorted(order) != list(range(n)):
            return False
        pos = {c: i for i, c in enumerate(order)}
        return all(pos[b] < pos[a] for a, b in prereqs)   # b before a

    assert is_valid(findOrder(2, [[1, 0]]), 2, [[1, 0]])
    assert is_valid(findOrder(4, [[1, 0], [2, 0], [3, 1], [3, 2]]), 4,
                    [[1, 0], [2, 0], [3, 1], [3, 2]])      # the diamond
    assert findOrder(2, [[1, 0], [0, 1]]) == []            # cycle -> impossible
    assert is_valid(findOrder(1, []), 1, [])
    print("all passed")
