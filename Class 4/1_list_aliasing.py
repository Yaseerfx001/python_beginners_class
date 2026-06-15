"""
# List Aliasing in Python
# Prepared by Jason & Joseph

"List aliasing is a dark doppelganger effect - two names for the same entity. 
When one changes, the other follows, bound by an unseen force. 
Many a programmer has been driven to madness by the silent puppetry of reference variables." 
- From 'Haunted References: A Memory Management Horror'

## UNDERSTANDING LIST ALIASING

List aliasing is a fundamental concept in Python that occurs when two or more variables refer to 
the same list object in memory. This happens because in Python, variables don't actually contain 
the list data - they contain references (or pointers) to the list in memory.

Understanding list aliasing is crucial because it can lead to unexpected behavior if you're not 
aware of it. When you modify a list through one variable, the changes are visible through all 
aliases of that list.

### The Problem with List Aliasing

Let's see list aliasing in action:

```python
# Create a list
original_list: list = [1, 2, 3, 4, 5]

# Create another variable that refers to the same list
aliased_list: list = original_list

# Modify the list through the alias
aliased_list.append(6)

# Check both variables
print("Original list:", original_list)  # [1, 2, 3, 4, 5, 6]
print("Aliased list:", aliased_list)    # [1, 2, 3, 4, 5, 6]
```

Notice that when we added an element through `aliased_list`, it also appeared in `original_list`. 
This is because both variables refer to the same list in memory.

Here's a visual representation:

```
Memory:
   [1, 2, 3, 4, 5, 6]  <---- original_list
                        <---- aliased_list
```

Both variables point to the same list object.

### When Does Aliasing Occur?

Aliasing happens when you:

1. **Assign a list to another variable**:
   ```python
   a: list = [1, 2, 3]
   b: list = a  # Now b is an alias of a
   ```

2. **Pass a list to a function**:
   ```python
   def modify_list(lst: list) -> None:
       lst.append(99)  # This modifies the original list
   
   my_list: list = [1, 2, 3]
   modify_list(my_list)
   print(my_list)  # [1, 2, 3, 99]
   ```

3. **Return a list from a function without copying**:
   ```python
   def get_list() -> list:
       return some_list  # Returns a reference, not a copy
   
   some_list: list = [1, 2, 3]
   another_list: list = get_list()  # another_list is an alias of some_list
   ```

### The Problem in Practice

Aliasing can lead to bugs when you think you're working with an independent copy of a list, 
but you're actually modifying the original:

```python
def process_scores(scores: list) -> list:
    # Programmer intends to work with a copy, but is actually modifying the original
    result: list = scores  # This creates an alias, not a copy
    
    # Sort the scores (modifies the list in-place)
    result.sort()
    
    # Remove the lowest score
    result.pop(0)
    
    return result

# Original scores
student_scores: list = [85, 92, 78, 90, 87]
print("Original scores:", student_scores)

# Process the scores
processed: list = process_scores(student_scores)
print("Processed scores:", processed)

# Original scores have been modified!
print("Original scores after processing:", student_scores)
```

In this example, the programmer's intentions are betrayed by the silent conspiracy of references.
The original list is modified without consent, a victim of aliasing - like a voodoo doll,
when you stick pins in the copy, the original feels the pain. Both variables point to the same
list in memory, an unholy twinning that brings chaos to your carefully planned program.

## THE SOLUTION: COPYING LISTS

To avoid unintended modifications, you can create a true copy of a list rather than an alias.
Python provides several ways to copy a list:

### 1. Using the list.copy() Method

The simplest way to create a copy of a list is to use the built-in `copy()` method:

```python
original: list = [1, 2, 3, 4, 5]
copy_of_list: list = original.copy()

# Now modifying the copy won't affect the original
copy_of_list.append(6)

print("Original list:", original)      # [1, 2, 3, 4, 5]
print("Copied list:", copy_of_list)    # [1, 2, 3, 4, 5, 6]
```

### 2. Using Slicing

You can also use the slice operator `[:]` to create a copy of the entire list:

```python
original: list = [1, 2, 3, 4, 5]
copy_of_list: list = original[:]  # Creates a copy of the whole list

# Modifying the copy won't affect the original
copy_of_list.append(6)

print("Original list:", original)      # [1, 2, 3, 4, 5]
print("Copied list:", copy_of_list)    # [1, 2, 3, 4, 5, 6]
```

### 3. Using the list() Constructor

Another way to create a copy is to use the `list()` constructor:

```python
original: list = [1, 2, 3, 4, 5]
copy_of_list: list = list(original)  # Creates a new list with the same elements

# Modifying the copy won't affect the original
copy_of_list.append(6)

print("Original list:", original)      # [1, 2, 3, 4, 5]
print("Copied list:", copy_of_list)    # [1, 2, 3, 4, 5, 6]
```

### Fixing Our Previous Example

Let's fix the previous example to use a proper copy:

```python
def process_scores(scores: list) -> list:
    # Create a copy to avoid modifying the original
    result: list = scores.copy()  # or list(scores) or scores[:]
    
    # Sort the scores (modifies the list in-place)
    result.sort()
    
    # Remove the lowest score
    result.pop(0)
    
    return result

# Original scores
student_scores: list = [85, 92, 78, 90, 87]
print("Original scores:", student_scores)

# Process the scores
processed: list = process_scores(student_scores)
print("Processed scores:", processed)

# Original scores remain unchanged
print("Original scores after processing:", student_scores)
```

Now, the original list `student_scores` will remain unchanged.

## SHALLOW VS. DEEP COPYING

The copying methods we've discussed so far create what is called a "shallow copy". This works fine 
for lists of simple data types (like numbers and strings), but can still cause problems with lists 
that contain other lists or mutable objects.

### Shallow Copy Limitations

A shallow copy creates a new list, but the elements in the list are still references to the 
original elements. This means that if the list contains mutable objects (like other lists), 
modifying those nested objects will affect both the original and the copy:

```python
# Original list with a nested list
original: list = [1, 2, [3, 4, 5]]

# Create a shallow copy
shallow_copy: list = original.copy()

# Modify the nested list through the copy
shallow_copy[2].append(6)

print("Original:", original)      # [1, 2, [3, 4, 5, 6]]
print("Shallow copy:", shallow_copy)  # [1, 2, [3, 4, 5, 6]]
```

Notice that the nested list was modified in both the original and the copy.

### Deep Copy Solution

For cases where you need a completely independent copy, including nested mutable objects, 
you can use the `deepcopy()` function from the `copy` module:

```python
import copy

# Original list with a nested list
original: list = [1, 2, [3, 4, 5]]

# Create a deep copy
deep_copy: list = copy.deepcopy(original)

# Modify the nested list through the copy
deep_copy[2].append(6)

print("Original:", original)      # [1, 2, [3, 4, 5]]
print("Deep copy:", deep_copy)    # [1, 2, [3, 4, 5, 6]]
```

With a deep copy, modifying the nested list in the copy doesn't affect the original.

## PRACTICAL EXAMPLES

Let's see some practical examples of list aliasing and copying in action:

### Example 1: Modifying Function Parameters

```python
def add_tax(prices: list, tax_rate: float) -> list:
    # Create a copy to avoid modifying the original
    result: list = prices.copy()
    
    # Add tax to each price
    for i in range(len(result)):
        result[i] = result[i] * (1 + tax_rate)
    
    return result

# Original prices
item_prices: list = [10.0, 20.0, 30.0, 40.0]
print("Original prices:", item_prices)

# Calculate prices with tax
with_tax: list = add_tax(item_prices, 0.1)  # 10% tax
print("Prices with tax:", with_tax)

# Original prices remain unchanged
print("Original prices after calculation:", item_prices)
```

### Example 2: Working with 2D Lists (Matrices)

```python
def zero_out_negatives(matrix: list) -> list:
    # Create a deep copy for nested lists
    import copy
    result: list = copy.deepcopy(matrix)
    
    # Replace negative values with zero
    for i in range(len(result)):
        for j in range(len(result[i])):
            if result[i][j] < 0:
                result[i][j] = 0
    
    return result

# Original matrix
data: list = [
    [1, -2, 3],
    [-4, 5, -6],
    [7, -8, 9]
]
print("Original matrix:")
for row in data:
    print(row)

# Process the matrix
processed: list = zero_out_negatives(data)
print("\nProcessed matrix:")
for row in processed:
    print(row)

# Original matrix remains unchanged
print("\nOriginal matrix after processing:")
for row in data:
    print(row)
```

### Example 3: Copying When Appending to Lists

```python
def add_to_history(command: str, history: list = None) -> list:
    # Create a new list if None is provided
    # This avoids the "mutable default argument" problem
    if history is None:
        history = []
    
    # Create a copy to be safe
    result: list = history.copy()
    
    # Add the command to the history
    result.append(command)
    
    return result

# Start with an empty history
command_history: list = []
print("Initial history:", command_history)

# Add commands one by one
command_history = add_to_history("ls", command_history)
command_history = add_to_history("cd /home", command_history)
command_history = add_to_history("mkdir test", command_history)

print("Final history:", command_history)
```

## IDENTIFYING LIST ALIASING

To check if two variables reference the same list object, you can use the `is` operator, 
which checks for identity (same object in memory) rather than equality (same value):

```python
a: list = [1, 2, 3]
b: list = a         # Alias (same object)
c: list = a.copy()  # Copy (different object with same values)

# Check identity
print("a is b:", a is b)  # True (same object)
print("a is c:", a is c)  # False (different objects)

# Check equality (same values)
print("a == b:", a == b)  # True
print("a == c:", a == c)  # True
```

You can also use the built-in `id()` function to get the unique identifier of an object:

```python
print("id(a):", id(a))
print("id(b):", id(b))  # Same as id(a)
print("id(c):", id(c))  # Different from id(a)
```

If two variables have the same `id()`, they reference the same object.

## BEST PRACTICES

Here are some best practices to avoid problems with list aliasing:

1. **Always copy lists when you don't intend to modify the original**:
   ```python
   def process_data(data: list) -> list:
       result: list = data.copy()  # Create a copy
       # Process the data...
       return result
   ```

2. **Be explicit about whether a function modifies its arguments**:
   ```python
   # This function modifies the list in-place
   def sort_in_place(data: list) -> None:
       data.sort()
       
   # This function returns a new sorted list
   def sorted_copy(data: list) -> list:
       return sorted(data)
   ```

3. **Use deep copying when dealing with nested lists or objects**:
   ```python
   import copy
   
   def process_nested(data: list) -> list:
       result: list = copy.deepcopy(data)
       # Process the data...
       return result
   ```

4. **Be careful with default mutable arguments**:
   ```python
   # Problematic: default list is created once
   def add_item_bad(item: str, items: list = []) -> list:
       items.append(item)
       return items
   
   # Better: create a new list each time
   def add_item_good(item: str, items: list = None) -> list:
       if items is None:
           items = []
       items.append(item)
       return items
   ```

5. **Consider using immutable data structures (like tuples) when appropriate**:
   ```python
   # Tuple can't be modified after creation
   coordinates: tuple = (10, 20)
   ```

## CONCLUSION

List aliasing is a critical concept to understand in Python programming. When variables reference 
the same list object, changes made through one variable affect the list as seen through all other 
variables that reference it.

To avoid unintended modifications, you can use various methods to create copies of lists:
- `list.copy()` method
- Slicing with `[:]`
- `list()` constructor
- `copy.deepcopy()` for nested structures

Understanding list aliasing and copying is essential for writing correct and predictable Python code, 
especially when working with functions that manipulate lists or when dealing with complex data structures.

Remember: When in doubt, create a copy!
"""
