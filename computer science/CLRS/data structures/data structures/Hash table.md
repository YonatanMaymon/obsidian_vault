A hash table is a [[Data structures|Data structure]] that implements a [[Dictionary]]. A hash table uses a [[Hash function]] to compute an index to an array of slots from which the value can be found. 

![[Drawing 2026-01-15 13.58.08.excalidraw]]

Most hash table designs employ an [[Hash function#Imperfect Hash Function|imperfect hash function]]. Which means there is a need to handle [[Hash collision|Hash collisions]]. Common strategies to handle hash collisions include chaining and open addressing.

#### Load factor
let m be the size of the table and n the amount of items stored in it, we define the load factor as $\alpha=\frac{n}{m}$. Meaning the average number of items in a cell