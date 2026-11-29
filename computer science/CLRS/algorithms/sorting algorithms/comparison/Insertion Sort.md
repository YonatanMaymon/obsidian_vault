### Concept Overview

Insertion Sort is a simple, intuitive sorting algorithm that builds the final sorted array (or list) one item at a time. It works similarly to the way you might sort playing cards in your hands.

- **The Split:** The array is virtually split into a **sorted** part (left side) and an **unsorted** part (right side).
    
- **The Process:** Values from the unsorted part are picked one by one and placed at the correct position in the sorted part.
    
- **The Shift:** To insert an element into the sorted section, you shift larger elements to the right to make space.
    

### Pseudocode


```
procedure insertionSort(A)
    n = length(A)
    for i from 2 to n do:
        key = A[i]
        j = i - 1
        while j > 0 and A[j] > key do:
            A[j + 1] = A[j]
            j = j - 1
        A[j + 1] = key

end procedure
```

### Complexity Analysis

|**Metric**|**Complexity**|**Notes**|
|---|---|---|
|**Best Case Time**|$O(n)$|Occurs when the array is already sorted.|
|**Average Case Time**|$O(n^2)$|Occurs when elements are in random order.|
|**Worst Case Time**|$O(n^2)$|Occurs when the array is in reverse order.|
|**Space Complexity**|$O(1)$|It is an **in-place** sorting algorithm (requires very little extra memory).|
