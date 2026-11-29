FIFO with priority, meaning FIFO for each layer of importance, the ones with higher priority goes out first no metter what.
a priority queue (תור קדימויות) is a [[Data structures|Data structure]] for handling a group of objects, S, where each object is assigned a key, it is often implemented with a [[Binary heap|Heap]], and is similar to a regular [[Queue]].

### Operations
just like a heap a priority queue can be max or min, max-priority queue has the following operations:
- `Insert (S,k)` : add an element to set
- `Maximum(S)` : return the element with highest priority
- `ExtractMax(S)` : remove the element with highest priority from set
- `IncreaseKey(S,x,k)` : increase the key of an element `x` to the new value `k`

### Implementation
when implemented with a heap:
###### Implementation of `Insert(S,x)` :
```
HeapInsert(S,key)
	heapSize[A] += 1
	A[heapSize[A]] = -infinity
	HeapIncreaseKey(S,heapSize[A],key)
```
*Time complexity :* same as Heap-Increase-Key which is $O\left(\lg n\right)$
###### Implementation of `Maximum(S)` :
```
HeapMaximum(S)
	return A[1]
```
*Time complexity :*  $O\left(1\right)$
###### Implementation of `ExtractMax(S)` :
```
HeapExtractMax(S)
	if heapSize[A]<1
		then error "heap underflow"
	max = A[1]
	A[1] = A[heapSize[A]]
	heapSize[A] -= heapSize[A]
	MaxHeapify(A,1)
	return max
```
*Time complexity :*  Same as [[Binary heap#Max-Heapify|Max-Heapify]], $O\left(\lg n\right)$ 
###### Implementation of `IncreaseKey(S,x,k)` :
```
HeapIncreaseKey(S,x,key)
	if key < A[x]
		then error "new key is smaller"
	A[x] = key
	while x > 1 and A[Perent(x)] < A[x]
		do exchange(A[x],A[Perent(x)])
		x = Perent(x)
```
*Time complexity :* $O\left(\lg n\right)$, since the longest route to the root is $O\left(\lg n\right)$
