An Euler circuit is a closed walk in a [[Graph]] that uses every edge exactly once; an Euler path does the same but may end at a different vertex than it started. Hierholzer's algorithm finds one in linear time, much like [[חיפוש לעומק (DFS)|DFS]].

Proofs of the undirected conditions (in Hebrew): [[מסלול ומעגל אוילר]].

### Existence Conditions

| **Graph type** | **Euler circuit**                          | **Euler path**                                                       |
| -------------- | ------------------------------------------ | -------------------------------------------------------------------- |
| **Undirected** | every vertex has even degree               | exactly $0$ or $2$ vertices have odd degree                          |
| **Directed**   | $in(v) = out(v)$ for every vertex          | one vertex has $out - in = 1$, one has $in - out = 1$, the rest are equal |

In both cases, all vertices with degree $> 0$ must be in one connected component.

### Concept Overview (Hierholzer)
- Start at any vertex with edges (for a path, start at an odd-degree vertex, or at the one with $out - in = 1$).
- Keep following unused edges, deleting each as you go, until you get stuck. In a graph that meets the conditions, you get stuck at the start vertex, which closes a cycle.
- Backtrack. When a vertex on the cycle still has unused edges, start a sub-cycle from it and splice it into the cycle.
- Vertices are added to the circuit as they are popped, so the circuit comes out in reverse order.

### Pseudocode

```
procedure Euler-Circuit(G, s)
    stack = empty stack
    circuit = empty list
    push(stack, s)
    while stack is not empty do
        u = top(stack)
        if u has an unused edge (u, v) then
            mark edge (u, v) as used
            push(stack, v)
        else
            pop(stack)
            append u to circuit
        end if
    end while
    if length(circuit) != |E| + 1 then
        return "no Euler circuit (graph not connected)"
    end if
    return reverse(circuit)
end procedure
```

In an undirected graph, marking $(u, v)$ as used must also mark $(v, u)$.

### Complexity Analysis

| **Metric** | **Complexity** | **Notes**                                    |
| ---------- | -------------- | -------------------------------------------- |
| **Time**   | $O(V+E)$       | Every edge is pushed and popped once.        |
| **Space**  | $O(V+E)$       | For the stack, the circuit and the used marks. |
