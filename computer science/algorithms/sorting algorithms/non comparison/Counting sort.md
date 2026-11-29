### Concept Overview
For a given [[Array]] A of size n, we assume that each member is a whole number between 0 and k. 
##### The General Concept
Lets say the array consists of different numbers, for each x in A we find the amount of numbers that are smaller then x, i, and then we can say for sure that $A\left\lbrack i+1\right\rbrack$ should be equal to x.
Then there are little changes made for the case where the array have some equal members.

### Pseudocode 
```pcode
# B is the array that will hold the sorted output
CountingSort(A,B,k)
	for i = 0 to k
		do C[i] = 0
	for i = 1 to length[A]
		do C[A[i]] += 1
	# now C[i] contains the number of elements = i
	for i = 1 to k
		do C[i] += C[i-1]
	# now C[i] contains the number of elements <= i
	for i = length[A] down to 1
		do B[C[A[i]]] = A[i]
		C[A[i]] -= 1 
```

### Complexity analysis
if $k=O\left(n\right)$ then the time complexity is $O\left(n\right)$ 