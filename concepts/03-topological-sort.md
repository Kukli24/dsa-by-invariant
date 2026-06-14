# 3.x — Topological Sort (ordering under dependencies)

This file makes both algorithms and the cycle-detection invariant airtight.

---

## 1. The invariant — what a topo order IS
A linear ordering of the vertices of a **directed** graph such that for **every edge `u → v`, `u` comes
before `v`**. Read edges as "must come before" / prerequisites. A topo order = any full schedule that
respects all prerequisites (usually NOT unique).

## 2. Existence condition (the whole game)
A topological order **exists iff the graph is a DAG** (no directed cycle).
*Why:* a cycle `A→B→C→A` demands A before A — impossible. **Therefore every topo-sort algorithm is also a
cycle detector.** Those are two faces of one thing.

## 3. Recognition fingerprint
1. Items have **dependencies / ordering constraints** ("must come before", "prerequisite", "depends on").
2. Modelable as a **directed graph** (edge = the "before" relation).
3. Asked for **a valid order**, or **"is it even possible?"** (= "is it a DAG?").
Tells: course schedule, build order, task/job scheduling, package deps, "is this sequence possible?"

---

## 4. Kahn's algorithm (BFS / indegree-peeling) — the intuitive one
**Mechanism (derived, not memorized):**
- A node is **safe to place** the moment its **indegree == 0** (all prerequisites already placed).
- Maintain a **queue/pool of all current indegree-0 nodes.**
- Pop one → append to output → for each neighbor it points to, **decrement that neighbor's indegree**;
  if a neighbor's indegree hits **0**, it's newly safe → push it.
- A node with multiple incoming edges WAITS until *all* are decremented (this is why it's counting,
  NOT path-following — the DFS trap).

**Cycle detection (the precision point):** count nodes you actually pop.
> `len(output) == n` → DAG, `output` is a valid order.
> `len(output) <  n` → some nodes never reached indegree 0 (locked in a cycle) → **no valid order.**
Nodes in a cycle each keep indegree ≥ 1 from within the cycle, so they never enter the queue.
NOT detectable via indegree *values* or their sum (sum of indegrees = #edges, always).

**Template:**
```python
from collections import deque

def kahn(n, edges):                       # edges: list of (u -> v) meaning u before v
    graph = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        graph[u].append(v)
        indeg[v] += 1                     # v gains a prerequisite

    q = deque(i for i in range(n) if indeg[i] == 0)   # all initially-free nodes
    order = []
    while q:
        node = q.popleft()
        order.append(node)
        for nxt in graph[node]:
            indeg[nxt] -= 1               # one prerequisite satisfied
            if indeg[nxt] == 0:
                q.append(nxt)

    return order if len(order) == n else []            # [] == cycle / impossible
```
**Complexity:** O(V + E) time, O(V + E) space. (Build graph O(E), each node/edge processed once.)

---

## 5. DFS algorithm (post-order + reverse)
Idea: DFS from each unvisited node; a node is appended to output AFTER all its descendants are
done (post-order); the topo order is the **reverse** of post-order finish times. Cycle detection here
uses **3-color / on-stack** marking (white=unseen, gray=in current recursion stack, black=done): seeing a
**gray** node again = back edge = cycle. (Kahn's counts; DFS colors — same invariant, different bookkeeping.)

---

## 6. Confusion pair to keep straight
**Kahn's vs DFS:** Kahn's = *count* indegrees, harvest zeros (BFS-ish, iterative, gives lexicographically
controllable order via a heap). DFS = *color* nodes, reverse post-order (recursive, natural for finish
times). Both O(V+E). Both detect cycles — Kahn's by `count < n`, DFS by hitting a gray node.

---

## 7. Self-check
- [ ] State the invariant + existence condition (DAG iff orderable) from memory.
- [ ] Write Kahn's from blank, with the `len(order) < n` cycle check, explain why a multi-indegree node waits.
- [ ] Write DFS topo (reverse post-order) with 3-color cycle detection from blank.
- [ ] Solve 2 unseen problems clean (e.g. LC 207, LC 210, LC 269 Alien Dictionary), O(V+E) stated.

Complexity nuance: for a fixed alphabet, V and E are constant ⇒ cost is O(C) = reading the input,
not O(V+E).
