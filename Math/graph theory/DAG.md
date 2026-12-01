A DAG (Directed Acyclic Graph) is a directed [[Graph]] with no cycles, so you can never follow edges from a vertex and get back to it.

### Properties
- every DAG has at least one **source** (in-degree 0) and at least one **sink** (out-degree 0).
- the vertices of a DAG can be put in a **topological order**: a linear order where every edge $(u,v)$ goes from $u$ to a vertex $v$ that comes after it.
- a directed graph is a DAG if and only if a [[חיפוש לעומק (DFS)|DFS]] on it finds no back edges (see [[סיווג קשתות ב-DFS]]).

### Topological Sort
a topological order can be found in $O(V+E)$ with [[חיפוש לעומק (DFS)|DFS]], see [[סדר מיון טופולוגי]].

### Uses
- scheduling tasks with dependencies (a task's edges point to the tasks that depend on it).
- build systems and package managers (compile order).
- shortest and longest paths in $O(V+E)$, by relaxing edges in topological order.
