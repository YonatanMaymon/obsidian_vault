In [[Computer science]], a **graph** $G=(V,E)$ is a data structure made of a set of vertices $V$ and a set of edges $E$, where each edge connects two vertices.

### Types
- An **undirected graph** is a graph in which edges have no direction, $(u,v)$ is the same as $(v,u)$.

- A **directed graph** is a graph in which each edge goes from one vertex to another, $(u,v)$ is not the same as $(v,u)$.

- A **[[DAG]]** is a directed graph with no cycles.

- A **weighted graph** is a graph in which each edge has a weight (cost).

- A **connected graph** is an undirected graph in which there is a path between every two vertices.

### Terms
- **degree** of a vertex: the number of edges touching it. in a directed graph it is split into **in-degree** and **out-degree**.
- **path:** a sequence of vertices where each two consecutive vertices are connected by an edge.
- **cycle:** a path that starts and ends at the same vertex.

### Representations

| **Representation**   | **Space**    | **Check edge $(u,v)$** | **Notes**                                    |
| -------------------- | ------------ | ---------------------- | -------------------------------------------- |
| **Adjacency list**   | $O(V+E)$     | $O(\deg(u))$           | Each vertex keeps a list of its neighbors, good for sparse graphs. |
| **Adjacency matrix** | $O(V^2)$     | $O(1)$                 | A $V\times V$ matrix, cell $(u,v)$ is 1 if the edge exists, good for dense graphs. |

Full details: [[ייצוג גרפים]].

### Uses
- [[Graph algorithms]]
