A **hash function** is any function that can be used to map data of arbitrary size to fixed-size values. The values returned by a hash function are called _hash values_. 

A good hash function satisfies two basic properties: it should be very fast to compute, and it should minimize [[Hash collision]].

Let $h:U\to\left\lbrace0,1,\ldots,m-1\right\rbrace$ be the hash function, $U$ is the group containing all possible data input and m be the size of the output values group.
Usually (since $U$ is arbitrarily large) $\left|U\right|>m$, which means $h$ must be an [[Hash function#Imperfect Hash Function|Imperfect Hash Function]].

#### Perfect Hash Function
when a hash function is an [[פונקציה#פונקציה חד חד ערכית|Injective function]] the function is also called a perfect hash function.
#### Imperfect Hash Function
An imperfect hash function is a hash function that is non [[פונקציה|Injective]].
In a imperfect hash function there is at list two different values in $U$ that have the same hash value, this is called a [[Hash collision]].

### Methods
##### Division method
Function: $h\left(k\right)=k\bmod m$
###### m choosing limitations
when using the division method its best to chose m value that is a prime number and far from a power of 2

##### Multiplication method
for $A\approx\frac{\left(\sqrt5-1\right)}{2}$
Function: $h\left(k\right)=\lfloor m\left(kA\bmod1\right)\rfloor$
An advantage of using this method is that there is no limitations for choosing m

### Uses
- [[Hash table]]
- [[Cryptography]]
