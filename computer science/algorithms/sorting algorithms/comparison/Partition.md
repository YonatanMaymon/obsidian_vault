### Concept Overview
the algorithm split an array in to two based on a pivot, the left side will be smaller or equal to the pivot and the right side bigger than the pivot

### Pseudocode
here is an implementation of partition with the pivot as the last member of the sub array 

```
Partition(A,p,r)
	x = A[r]
	i = p
	for j = p to r-1 do
		if A[j]<=x then
			exchange(A[i],A[j])
			i++
			
	exchange(A[i],A[r])
	return i
```
randomized version:
```
RandomizedPartition(A,p,r)
	i = Random(p,r)
	exchange(A[r],A[i])
	return Partition(A,p,r)
```

### Complexity analysis
**time complexity :** $O\left(n\right)$
**space complexity :** $O\left(1\right)$