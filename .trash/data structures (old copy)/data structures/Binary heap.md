Binary heap is a [Data structure]([[Data structures]]) that can be seen as a complete [[Binary tree]].

### Structure

the root of the heap is $A\left\lbrack1\right\rbrack$
and for a given node index i
```
Parent(i)
	return floor(i/2)

Left(i)
	return 2i

Right(i)
	return 2i+1
```

a heap can be either max-heap or min-heap
for max-heap: $A\left\lbrack Parent\left(i\right)\right\rbrack\ge A\left\lbrack i\right\rbrack$
and for min-heap: $A\left\lbrack Parent\left(i\right)\right\rbrack\le A\left\lbrack i\right\rbrack$

### Properties
- **heap-size :** the size of the heap

### Operations
all operations for max-heap can easily be modified for min-heap
##### Max-Heapify
given an [[Array]] A and an index of a node i, assuming that both children of $A\left\lbrack i\right\rbrack$ are max-heaps, Max-Heapify transform the sub-tree that start at i into a max-heap
```
MaxHeapify(A,i)
	l = Left(i)
	r = Right(i)
	if l <= heapSize[A] and A[l] > A[i]
		then largest = l
		else largest = i
		
	if r <= heapSize[A] and A[r] > A[largest]
		then largest = r
	
	if largest != i
		then exchange(A[i],A[largest])
		MaxHeapify(A,largest)
```

##### Build-Max-Heap
given an [[Array]] Build-Max-Heap transforms it into a max-heap
```
BuildMaxHeap(A)
	heapSize[A] = length[A]
	for i = floor(length[A]/2) down to 1
		do MaxHeapify(A,i)
```
