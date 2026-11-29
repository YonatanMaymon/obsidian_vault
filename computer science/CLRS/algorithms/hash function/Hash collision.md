A hash collision is when two distinct pieces of data in a [[Hash table]] share the same [[Hash function|hash value]].

## Collision resolution
In hash tables, since hash collisions are inevitable, hash tables have mechanisms of dealing with them, known as collision resolutions. Two of the most common strategies are:
### Chaining
the chaining method creates a [[Linked List]] from all items colliding in the same cell, this list goes in to the cell.
#### Time complexity:
in a hash table that uses chaining the time complexity of each [[Dictionary#Operations|dictionary operation]] is
- insert: $O\left(1\right)$
- delete: $O\left(1\right)$
- search: let $\alpha$ be [[Hash table#Load factor|the tables load factor]] $O\left(1+\alpha\right)$

### Open addressing
in open addressing a hash collision is resolved by probing, or searching through alternative locations in the array (the _probe sequence_) until either the target record is found, or an unused array slot is found, which indicates that there is no such key in the table.
#### Schemes
open addressing uses a two variables [[Hash function]] to create a probe sequence, $h:U\times\left\lbrace0,1,\ldots,m-1\right\rbrace\to\left\lbrace0,1,\ldots m-1\right\rbrace$
let $h^{\prime}:U\to\left\lbrace0,1,\ldots,m-1\right\rbrace$ be a normal [[Hash function]].
Well-known probe sequences include:
- Linear probing: in which the interval between probes is fixed.  $h\left(k,i\right)=\left(h^{\prime}\left(k\right)+i\right)\bmod m$.
  this method has a problem called primary clustering, a cell with a sequence of i used cells behind him has a $\frac{i+1}{m}$ chance to be used next, therefore long sequences of cells tend to get longer
  
- Quadratic probing: in which the interval between probes increases linearly
  $h\left(k,i\right)=\left(h^{\prime}\left(k\right)+c_1i+c_2i^2\right)\bmod m$.
  it has less clustering then linear probing
  
- double hashing: in which the interval between probes is fixed for each record but is computed by another hash function $h_2$.
  $h\left(k,i\right)=\left(h_1\left(k\right)+ih_2\left(k\right)\right)\bmod m$.
  it has almost no clustering