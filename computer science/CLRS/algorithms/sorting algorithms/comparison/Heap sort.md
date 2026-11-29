### Concept Overview
for a given array A, we do the following steps:
- transform the array into a maximum [[Binary heap||Heap]] with [[Binary heap#Build-Max-Heap |Build-Max-Heap]].
- since A is a max-heap the biggest number in A is the root, $A\left\lbrack1\right\rbrack$, we can place him at his final correct spot by exchanging him with $A\left\lbrack n\right\rbrack$.
- notice $A\left\lbrack2\right\rbrack,A\left\lbrack3\right\rbrack$ are both the roots of different max-heaps, we then [[Binary heap#Max-Heapify |Max-Heapify]] A and we end up with a max-heap again
- repeat step 2 until A is sorted

### Pseudocode
```
HeapSort(A)
	BiuldMaxHeap(A)
	for i = length[A] downto 2
		do exchage(A[1],A[i])
		heapSize[A] -= 1
		MaxHeapify(A,1)
```

### Complexity Analysis
| **Metric**            | **Complexity** |
| --------------------- | -------------- |
| **Best Case Time**    | $O(n \log n)$  |
| **Average Case Time** | $O(n \log n)$  |
| **Worst Case Time**   | $O(n \log n)$  |
| **Space Complexity**  | $O(1)$         |
