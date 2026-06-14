"""
LC 210 — Course Schedule II   ·  Topological sort (Kahn's)
=========================================================

There are `numCourses` courses labeled 0 .. numCourses-1. `prerequisites[i] = [a, b]`
means: to take course `a` you must FIRST take course `b`  (i.e. dependency edge b -> a).

Return ANY valid order in which you can take all courses. If it's impossible to finish
all courses (a cycle exists), return [].

--------------------------------------------------------------------------------
Example 1:
    Input:  numCourses = 2, prerequisites = [[1,0]]
    Output: [0,1]              # take 0, then 1

Example 2:
    Input:  numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]
    Output: [0,1,2,3]          # or [0,2,1,3] — both valid

Example 3 (cycle -> impossible):
    Input:  numCourses = 2, prerequisites = [[1,0],[0,1]]
    Output: []

--------------------------------------------------------------------------------
Constraints:
    1 <= numCourses <= 2000
    0 <= len(prerequisites) <= numCourses * (numCourses - 1)
    prerequisites[i].length == 2, all pairs distinct.

--------------------------------------------------------------------------------
Plan it before coding (say it out loud):
    - EDGE DIRECTION: prereq [a, b] means "b before a" -> edge  b -> a. So when you
      read [a, b]: which node's indegree goes up, a or b? (The one that DEPENDS.)
    - Build `graph` (adjacency: node -> list of nodes that depend on it) and `indeg`.
    - Seed the queue with every node whose indeg == 0.
    - Drain: pop -> append to order -> decrement each neighbor -> push neighbors that hit 0.
    - CYCLE CHECK: if len(order) == numCourses return order, else return [].

    Complexity target: O(V + E).
"""
from typing import List
from collections import deque


def findOrder(numCourses: int, prerequisites: List[List[int]]) -> List[int]:
    # 1. Build adjacency list `graph` and `indeg` array.
    #    Remember: [a, b] -> edge b -> a  (b is the prerequisite).
    adjList = {i:[] for i in range(numCourses)}
    indeg = [0] * numCourses

    for crs, pre in prerequisites:
        adjList[pre].append(crs)
        indeg[crs] += 1
    # 2. Seed queue with all indegree-0 nodes.
    queue = deque()
    for node in range(numCourses):
        if indeg[node] == 0:
            queue.append(node)
    order = []
    # 3. Drain the queue, building `order`; decrement neighbors, push new zeros.
    while queue:
        curr = queue.popleft()
        order.append(curr)
        for nei in adjList[curr]:
            indeg[nei] -= 1
            if indeg[nei] == 0:
                queue.append(nei)

    # 4. Return order if it covers all courses, else [] (cycle).
    return order if len(order) == numCourses else []


# ---- quick local checks ------------------------------------------------------
if __name__ == "__main__":
    def is_valid(order, n, prereqs):
        if len(order) != n or sorted(order) != list(range(n)):
            return False
        pos = {c: i for i, c in enumerate(order)}
        return all(pos[b] < pos[a] for a, b in prereqs)   # b before a

    assert is_valid(findOrder(2, [[1, 0]]), 2, [[1, 0]])
    assert is_valid(findOrder(4, [[1, 0], [2, 0], [3, 1], [3, 2]]), 4,
                    [[1, 0], [2, 0], [3, 1], [3, 2]])
    assert findOrder(2, [[1, 0], [0, 1]]) == []           # cycle -> impossible
    assert is_valid(findOrder(1, []), 1, [])
    print("all passed")
