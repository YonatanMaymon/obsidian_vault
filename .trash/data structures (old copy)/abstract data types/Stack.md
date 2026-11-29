In [[Computer science]] a stack is an [[Abstract data types (ADT)]] that have two main operations:
- **Push**, which adds an element to the collection.
- **Pop**, which removes and returns the most recently added element.
The operations of a stack make it a last in first out (LIFO) data structure.
The stack have a special property, `top[S]` that indexes the last object pushed.
### Implementation
```
StackEmpty(S)
	return top[s] = 0

Push(S,x)
	top[S] += 1
	S[top[S]] = x

Pop(S)
	if StackEmpty
		then error "underflow"
	else top[S] -= 1
		return S[top[S]+1]
```