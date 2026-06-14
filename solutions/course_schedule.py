"""
LC 207 — Course Schedule   ·  Topological sort
==============================================

`numCourses` courses labeled 0 .. numCourses-1. `prerequisites[i] = [a, b]`
means: to take course `a` you must FIRST take course `b`  (edge b -> a).

Return True if you can finish ALL courses, False if it's impossible (a cycle).

--------------------------------------------------------------------------------
Example 1:
    Input:  numCourses = 2, prerequisites = [[1, 0]]
    Output: True            # take 0, then 1

Example 2:
    Input:  numCourses = 2, prerequisites = [[1, 0], [0, 1]]
    Output: False           # 0 needs 1 and 1 needs 0 -> cycle

--------------------------------------------------------------------------------
Constraints:
    1 <= numCourses <= 2000
    0 <= len(prerequisites) <= 5000
    all prerequisite pairs distinct.

--------------------------------------------------------------------------------
Recognition checklist (say these out loud before writing any code):
    1. ENGINE:    Kahn's or DFS? Why that one here?
    2. DIRECTION: [a, b] -> which way does the arrow point? Which counter (indegree)
                  or color does that drive? Which nodes seed the start?
    3. CYCLE:     how does your chosen engine prove a cycle exists?
    4. COMPLEXITY: state it (unprompted) before you finish.
"""
from collections import deque
from typing import List


def canFinish(numCourses: int, prerequisites: List[List[int]]) -> bool:
    adjList = {i:[] for i in range(numCourses)}
    indeg = [0] * numCourses
    for crs, pre in prerequisites:
        adjList[pre].append(crs)
        indeg[crs] += 1
    q = deque()
    counter = 0
    for crs in range(numCourses):
        if indeg[crs] == 0:
            q.append(crs)

    while q:
        curr = q.popleft()
        for nei in adjList[curr]:
            indeg[nei] -= 1
            if indeg[nei] == 0:
                q.append(nei)
        counter += 1

    return counter == numCourses


# ---- quick local checks ------------------------------------------------------
if __name__ == "__main__":
    assert canFinish(2, [[1, 0]]) is True
    assert canFinish(2, [[1, 0], [0, 1]]) is False
    assert canFinish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) is True   # diamond
    assert canFinish(3, [[0, 1], [1, 2], [2, 0]]) is False          # 3-cycle
    assert canFinish(1, []) is True
    print("all passed")
