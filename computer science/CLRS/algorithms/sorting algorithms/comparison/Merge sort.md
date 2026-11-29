### Concept Overview

Merge Sort is a [[Divide and Conquer algorithm]].
##### Steps:
- **Divide:** Split the array into two halves.
    
- **Conquer:** Recursively sort each half.
    
- **Combine:** Merge the two sorted halves back together into a single sorted array.

### Pseudocode

```
procedure mergeSort(A: list of items)
    n = length(A)
    if n <= 1 then
        return A
    end if

    mid = n / 2
    left = new list containing A[0] to A[mid-1]
    right = new list containing A[mid] to A[n-1]

    left = mergeSort(left)
    right = mergeSort(right)

    return merge(left, right)
end procedure

procedure merge(left, right)
    result = new empty list
    while left is not empty and right is not empty do
        if left[0] <= right[0] then
            append left[0] to result
            remove first element from left
        else
            append right[0] to result
            remove first element from right
        end if
    end while

    while left is not empty do
        append left[0] to result
        remove first element from left
    end while

    while right is not empty do
        append right[0] to result
        remove first element from right
    end while

    return result
end procedure
```

### Complexity Analysis

| **Metric**            | **Complexity** | **Notes**                                                                                                    |
| --------------------- | -------------- | ------------------------------------------------------------------------------------------------------------ |
| **Best Case Time**    | $O(n \log n)$  | It always divides the array, regardless of order.                                                            |
| **Average Case Time** | $O(n \log n)$  | Consistent performance.                                                                                      |
| **Worst Case Time**   | $O(n \log n)$  | Highly predictable performance; never degrades to $O(n^2)$.                                                  |
| **Space Complexity**  | $O(n)$         | **Not in-place**. Requires extra memory to store the temporary sub-arrays during the split and merge phases. |
