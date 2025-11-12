## Pytrees: 

All execution nodes inherit from the `behaviour` class of pytrees

## **Types of Decision Nodes** 

`Selector`: execute a child based on cascading priorities [OR - EITHER OF CHILD HAVE TO RETURN TRUE FOR THIS NODE TO BE TRUE]
![alt text](image-1.png)

`Sequence`: execute children sequentially [AND - ALL THE CHILDREN HAVE TO RETURN SUCCESS FOR IT TO RETURN SUCCESS]
![alt text](image-2.png)

`Parallel`: execute children concurrently []
![alt text](image-3.png)

### Primitive (Leaf Nodes)
1. Action Node (Perform some Action)
2. Condition Node 

## Decision Type Nodes 
3. Sequence Node (All have to return true for the node to return True)
4. Fallback Node 
5. Parallel Node
5. Decorator (Inverter)


4. Store Information 


## Examples Worked Out

**Ex. 1: Simple Timed Execution** 

![alt text](image.png)

A simple Behaviour tree implmentation with one sequence node and 4 child nodes. 

All children return True after a delay of 1 second
No child is ticked (executed) twice. 



**Ex 2. Child Nodes will return True only after being ticked 'n' number of times** 



