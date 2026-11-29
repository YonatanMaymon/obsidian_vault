In [[Computer science]] a queue is an [[Abstract data types (ADT)]] that have two main operations:
- **Enqueue,** which adds one element to the rear of the queue
- **Dequeue,** which removes and returns one element from the front of the queue.
The operations of a queue make it a first in first out (FIFO) data structure.
A queue has two pointers that point to his start (`head[Q]`) and end (`tail[Q]`)
### Implementation
```
Enqueue(Q,x)
	Q[tail[Q]] = x
	if tail[Q] = length[Q]
		then tail[Q] = 1
		else tail[Q] += 1

Dequeue(Q)
	x = Q[head[Q]]
	if head[Q] = length[Q]
		then head[Q] = 1
		else head[Q] += 1
	return x
```
