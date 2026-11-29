Radix sort is one of the oldest [[Sorting algorithms]], he even predates the computer with his first use documented on 1887, before modern use with computers it was mainly use to sort punched cards.
### Concept Overview
for a given [[Array]] A of size n, consisting of numbers with d digits, Radix sort uses another [[Stable sorting algorithm]] (usually [[Bucket sort]]) to sort its members by one digit at a time, starting with the last digit. Since it uses a stable sort, the result after d iterations is a sorted array

### Pseudocode
```pcode
RadixSort(A,d)
	for i = 1 to d
		do stable sort array A on digit i
```

### Complexity analysis
lets say each digit is in between 0 and k-1, in total each digit has k options, if we use a [[Sorting algorithms#Non comparison sorts|non comparison sorting algorithm]] for each digit, each iteration of the for loop will be $O\left(n+k\right)$, in total we get time complexity of $O\left(d\left(n+k\right)\right)$, or in binary if $2^{r}\ge k$ then $O\left(\frac{d}{r}\left(n+2^{r}\right)\right)$ 