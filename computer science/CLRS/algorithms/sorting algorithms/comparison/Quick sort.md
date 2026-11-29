### Concept Overview
like [[Merge sort]] Quick sort is a [[Divide and Conquer algorithm]].
##### Steps:
- **Divide:** Split the array (using [[Partition]]) $A\left\lbrack p\ldots r\right\rbrack$ into two sub arrays $A\left\lbrack p..q-1\right\rbrack$ and $A\left\lbrack q+1..r\right\rbrack$, so that each member $A\left\lbrack p..q-1\right\rbrack$ is at most $A\left\lbrack q\right\rbrack$ and each member of $A\left\lbrack q+1..r\right\rbrack$ is smaller than $A\left\lbrack q\right\rbrack$

- **Conquer:** Recursively sort each array.

- **Combine:** since both array are sorted on the spot there is no need to merge them, there are already merged.

![[Sorting_quicksort_anim.gif]]

### Pseudocode

```
QuickSort(A,p,r)
	if(p<r)
		then q = Partition(A,p,r)
		QuickSort(A,p,q-1)
		QuickSort(A,q+1,r)
```

there is also another version of Quick sort that uses random sampling, this version prevent "bad players" from attacking the algorithm weak point and giving it a highly unlikely bad scenario to deal with

```
RandomizeQuickSort(A,p,r)
	if(p<r)
		then q = RandomizePartition(A,p,r)
		RandomizeQuickSort(A,p,q-1)
		RandomizeQuickSort(A,q+1,r)
```

### Complexity analysis
| **Metric**            | **Complexity**      | **Notes**                                  |
| --------------------- | ------------------- | ------------------------------------------ |
| **Best Case Time**    | $O(n \log n)$       |                                            |
| **Average Case Time** | $O(n \log n)$       | Consistent performance.                    |
| **Worst Case Time**   | $O\left(n^2\right)$ | highly improbable in randomized quick sort |
| **Space Complexity**  | $O(1)$              | **in-place**. constant amount of variables |