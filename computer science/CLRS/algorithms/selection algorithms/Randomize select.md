### Concept Overview
Randomize select is a [[Selection algorithms]] that uses [[Divide and Conquer algorithm|Divide and Conquer]] paradigm. The [[Algorithms|algorithm]] works vary similarly to [[Quick sort]], but instead of handling both portions of the divided array it handles only one.
##### Steps:
- **Divide:** Split the array (using [[Partition]]) $A\left\lbrack p\ldots r\right\rbrack$ into two sub arrays

- **Conquer:** Calculate the distance between the pivot, if this distance is k, the pivot is the kth number in the array,  else we recursively call the function with an altered k
### Pseudocode
```
RandomizeSelect(A,p,r,k)
	if p == r
		then return A[p]
	q = RandomizePartition(A,p,r)
	i = q - p + 1
	if i = k
		then return A[q]
	if k < i
		then return RandomizeSelect(A,p,q-1,k)
	return RandomizeSelect(A,q+1,r,k-i)
```

### Complexity Analysis
| **Metric**            | **Complexity**         | **Notes**                                                        |
| --------------------- | ---------------------- | ---------------------------------------------------------------- |
| **Best Case Time**    | $O(n)$                 | when first pivot is the answer                                   |
| **Average Case Time** | $O(n)$                 | most likly                                                       |
| **Worst Case Time**   | $O\left(n\lg n\right)$ | if all numbers are equal or by chance each pivot was the maximum |
| **Space Complexity**  | $O(1)$                 | in place                                                         |
