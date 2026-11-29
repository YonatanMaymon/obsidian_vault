Is a [[Binary tree]] with the key of each internal node being greater than all the keys in the respective node's left subtree and less than the ones in its right subtree.

## Operations
The time complexity of operations on the binary search tree is $O\left(h\right)$ where h is the height of the tree.
The time complexity is minimized when the tree is a [[Binary tree#Types|balanced tree]], this can be achieved by [[Binary search tree#Self balancing trees|self balancing]].
**The operations are:**
- Search
- Delete
- Insert
- Successor
- Predecessor
- Maximum
- Minimum
Therefore binary search tree can be used to implement [[Dictionary]] and [[Priority queue]]. 

## Traversal (סריקה)
A BST can be traversed in 3 main ways
- **Inorder tree walk**: Nodes from the left subtree get visited first, followed by the root node and right subtree. Such a traversal visits all the nodes in the order of non-decreasing key sequence.
- **Preorder tree walk**: The root node gets visited first, followed by left and right subtrees.
- **Postorder tree walk**: Nodes from the left subtree get visited first, followed by the right subtree, and finally, the root.

## Self balancing trees
- [[Red black tree]]