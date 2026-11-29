### 1. Concept Overview

It works by repeatedly stepping through the list, comparing adjacent elements, and swapping them if they are in the wrong order. This process is repeated until the list is sorted.
![[Bubble Sort 2026-01-15 19.20.43.excalidraw]]
### 2. Pseudocode

```pcode
BubbleSort(A)
    n = length(A)
    swapped = true
    
    while swapped = true do
        swapped = false
        for i from 1 to n - 1 do
            if A[i-1] > A[i] then
                swap(A[i-1], A[i])
                swapped = true
            end if
        end for
        n = n - 1
    end while
```

### 3. Complexity Analysis

| **Metric**            | **Complexity** | **Notes**                                                                        |
| --------------------- | -------------- | -------------------------------------------------------------------------------- |
| **Best Case Time**    | $O(n)$         | Occurs when the array is already sorted (using the `swapped` flag optimization). |
| **Average Case Time** | $O(n^2)$       | Occurs when elements are in random order.                                        |
| **Worst Case Time**   | $O(n^2)$       | Occurs when the array is in reverse order.                                       |
| **Space Complexity**  | $O(1)$         | It is an **in-place** sorting algorithm.                                         |