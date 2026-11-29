### 1. Concept Overview

Selection Sort works by repeatedly finding the **minimum element** (considering ascending order) from the unsorted part of the list and putting it at the beginning. The algorithm maintains two subarrays in a given array:

1. The **sorted subarray**, which is built up from left to right at the front of the list.
    
2. The **unsorted subarray**, which contains the remaining elements.
    

- **The Scan:** In every iteration, the algorithm scans the entire unsorted section to find the smallest value.
    
- **The Swap:** Once the smallest value is found, it is swapped with the first element of the unsorted section.
    

### 2. Pseudocode

Plaintext

```
procedure selectionSort(A: list of sortable items)
    n = length(A)
    for i from 1 to n - 1 do
        minIndex = i
        for j from i + 1 to n do
            if A[j] < A[minIndex] then
                minIndex = j
            end if
        end for
        
        if minIndex != i then
            swap(A[i], A[minIndex])
        end if
    end for
end procedure
```

### 3. Complexity Analysis

|**Metric**|**Complexity**|**Notes**|
|---|---|---|
|**Best Case Time**|$O(n^2)$|The algorithm must always iterate through the remaining items to find the minimum.|
|**Average Case Time**|$O(n^2)$|Consistent performance regardless of data order.|
|**Worst Case Time**|$O(n^2)$|Same as best and average cases.|
|**Space Complexity**|$O(1)$|It is an **in-place** sorting algorithm.|