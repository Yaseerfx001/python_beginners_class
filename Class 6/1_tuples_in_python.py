"""
# Tuples in Python
# Prepared by Jason & Joseph

"Tuples are the mummies of Python data structures - once created, 
their contents are preserved for eternity, wrapped in the immutable 
bandages of their parentheses." - From 'Data Structure Archaeology'

## INTRODUCTION TO TUPLES

A tuple is an ordered, immutable collection of elements. In simpler terms, it's a sequence of
items that cannot be changed once created. Tuples are similar to lists in many ways, but with
one critical difference: you cannot modify a tuple after it's created.

Think of a tuple as a container that can hold multiple items of different types. Once you've
sealed the container, you can't add, remove, or change any of the items inside.

### Creating Tuples

Tuples are created by enclosing elements in parentheses (), separated by commas.

```python
# Empty tuple
empty_tuple: tuple = ()

# Tuple with one element (note the comma!)
single_element: tuple = (42,)

# Tuple with multiple elements
numbers: tuple = (1, 2, 3, 4, 5)

# Tuple with mixed data types
mixed: tuple = (1, "Hello", 3.14, True)

# Tuple without parentheses (still works)
also_tuple: tuple = 1, 2, 3, 4, 5
```

Note: When creating a tuple with a single element, you must include a trailing comma.
Otherwise, Python will interpret it as a regular value in parentheses, not a tuple.

### Accessing Tuple Elements

You can access tuple elements using indexing, just like with strings and lists:

```python
coordinates: tuple = (10, 20, 30)

x: int = coordinates[0]  # 10
y: int = coordinates[1]  # 20
z: int = coordinates[2]  # 30

# Negative indexing (counting from the end)
last_element: int = coordinates[-1]  # 30
second_last: int = coordinates[-2]  # 20
```

Remember that indexing in Python starts at 0, so the first element is at index 0.

## IMMUTABILITY: THE KEY FEATURE OF TUPLES

The defining characteristic of tuples is that they are immutable, meaning they cannot be
changed after creation. This immutability has several implications:

1. You cannot add or remove elements
2. You cannot change existing elements
3. You cannot sort a tuple in-place

Let's see what happens if we try to modify a tuple:

```python
coordinates: tuple = (10, 20, 30)

# This will raise a TypeError
# coordinates[0] = 100
```

If you run this code, Python will raise a TypeError with the message:
"'tuple' object does not support item assignment"

However, if a tuple contains mutable objects like lists, the contents of those objects
can still be modified:

```python
data: tuple = ([1, 2, 3], "hello")

# This is allowed (modifying the list inside the tuple)
data[0][0] = 99

print(data)  # ([99, 2, 3], 'hello')

# But this is not allowed (modifying the tuple itself)
# data[0] = [4, 5, 6]  # TypeError
```

### Why Use Immutable Tuples?

Immutability provides several advantages:

1. **Safety**: Once created, a tuple cannot be accidentally modified
2. **Hashability**: Tuples can be used as dictionary keys (lists cannot)
3. **Performance**: Tuples can be more efficient than lists for some operations
4. **Clarity**: Using a tuple signals that the data should not change

## TYPE ANNOTATIONS FOR TUPLES

Python's type hints allow you to specify the expected types of tuple elements:

```python
from typing import Tuple

# Tuple of specific types
point: Tuple[int, int] = (10, 20)

# Tuple of any length with elements of the same type
numbers: Tuple[int, ...] = (1, 2, 3, 4, 5)

# Tuple with mixed types
record: Tuple[str, int, float] = ("John", 30, 175.5)
```

Using type annotations helps document your code and enables tools like static type checkers
to catch potential bugs before runtime.

## TUPLE UNPACKING

One of the most powerful features of tuples is the ability to unpack them into multiple variables
in a single assignment statement. This is also called "tuple unpacking" or "destructuring."

```python
# Basic unpacking
coordinates: tuple = (10, 20, 30)
x, y, z = coordinates

print(x)  # 10
print(y)  # 20
print(z)  # 30

# Unpacking with mixed types
person: tuple = ("John", 30, "Software Engineer")
name, age, job = person

print(name)  # "John"
print(age)   # 30
print(job)   # "Software Engineer"
```

The number of variables on the left side must match the number of elements in the tuple.
If they don't match, Python will raise a ValueError.

### Advanced Unpacking Techniques

Python also supports more advanced unpacking techniques:

1. **Using the asterisk (*) for variable-length unpacking**

```python
numbers: tuple = (1, 2, 3, 4, 5)

# Unpack the first element, then collect the rest in a list
first, *rest = numbers
print(first)  # 1
print(rest)   # [2, 3, 4, 5]

# Unpack the last element, collect the rest in a list
*beginning, last = numbers
print(beginning)  # [1, 2, 3, 4]
print(last)       # 5

# Unpack the first and last elements, collect the middle in a list
first, *middle, last = numbers
print(first)   # 1
print(middle)  # [2, 3, 4]
print(last)    # 5
```

2. **Ignoring values with underscore (_)**

```python
# If you don't need all values
person: tuple = ("John", 30, "New York", "Software Engineer")
name, age, _, job = person

print(name)  # "John"
print(age)   # 30
print(job)   # "Software Engineer"
# The city ("New York") is ignored
```

3. **Swapping variables using tuple unpacking**

```python
a: int = 5
b: int = 10

# Swap values without a temporary variable
a, b = b, a

print(a)  # 10
print(b)  # 5
```

This works because Python first creates a tuple (b, a) on the right side,
then unpacks it into the variables on the left side.

## TUPLE METHODS

Tuples have very few methods compared to lists, precisely because of their immutability.
The main methods are:

### 1. count()

Returns the number of times a specified element appears in the tuple.

```python
numbers: tuple = (1, 2, 3, 1, 4, 1, 5)
count_of_1: int = numbers.count(1)

print(count_of_1)  # 3
```

### 2. index()

Returns the index of the first occurrence of a specified element.

```python
fruits: tuple = ("apple", "banana", "cherry", "banana", "date")
banana_index: int = fruits.index("banana")

print(banana_index)  # 1 (first occurrence)

# To find later occurrences, you can specify a start index
next_banana: int = fruits.index("banana", 2)
print(next_banana)  # 3 (second occurrence)
```

If the element is not found, Python raises a ValueError.

### 3. len() function (not a method)

Although not a method of tuple, the built-in len() function is commonly used with tuples
to determine their length.

```python
fruits: tuple = ("apple", "banana", "cherry")
num_fruits: int = len(fruits)

print(num_fruits)  # 3
```

## PRACTICAL EXAMPLES

### Example 1: Representing RGB Colors

```python
# RGB colors as tuples
red: tuple = (255, 0, 0)
green: tuple = (0, 255, 0)
blue: tuple = (0, 0, 255)

# Function to check if a color is valid
def is_valid_rgb(color: tuple) -> bool:
    if len(color) != 3:
        return False
    
    for value in color:
        if not (0 <= value <= 255):
            return False
    
    return True

# Using tuple unpacking to work with colors
custom_color: tuple = (128, 64, 32)
r, g, b = custom_color

print(f"Red: {r}, Green: {g}, Blue: {b}")
print(f"Is valid RGB color: {is_valid_rgb(custom_color)}")
```

### Example 2: Returning Multiple Values from a Function

Tuples are great for returning multiple values from a function:

```python
def get_statistics(numbers: list) -> tuple:
    count: int = len(numbers)
    total: float = sum(numbers)
    average: float = total / count if count > 0 else 0
    minimum: float = min(numbers) if numbers else 0
    maximum: float = max(numbers) if numbers else 0
    
    return count, total, average, minimum, maximum

# Sample data
data: list = [4, 7, 2, 9, 5, 8, 3]

# Get statistics as a tuple
stats_tuple: tuple = get_statistics(data)
print(f"Statistics tuple: {stats_tuple}")

# Or use tuple unpacking directly
count, total, avg, min_val, max_val = get_statistics(data)
print(f"Count: {count}")
print(f"Total: {total}")
print(f"Average: {avg:.2f}")
print(f"Minimum: {min_val}")
print(f"Maximum: {max_val}")
```

### Example 3: Dictionary of Tuples

Tuples can be used as dictionary keys because they're immutable:

```python
# Using tuples as dictionary keys (coordinates -> value)
grid_values: dict = {
    (0, 0): "A",
    (0, 1): "B",
    (1, 0): "C",
    (1, 1): "D"
}

# Accessing values by coordinate
position: tuple = (0, 1)
value: str = grid_values[position]
print(f"Value at {position}: {value}")  # Value at (0, 1): B

# Iterating over the dictionary
for coords, value in grid_values.items():
    x, y = coords  # Unpacking the tuple
    print(f"At position ({x}, {y}): {value}")
```

## TUPLES VS. LISTS: WHEN TO USE EACH

Both tuples and lists store ordered collections of items, but they serve different purposes:

### Use Tuples When:
- The data should not change (immutable)
- You want to signal that the data won't change
- You need a hashable sequence (for dict keys or set elements)
- You're returning multiple values from a function
- The data represents a fixed structure (like coordinates, RGB values)

### Use Lists When:
- You need to modify the collection (add, remove, or change items)
- The collection's size might change
- You need in-place sorting or other mutable operations
- You're working with homogeneous data (all items of same type)
- You need list-specific methods like append(), insert(), etc.

## CONCLUSION

Tuples are a fundamental data structure in Python, providing an immutable, ordered collection of elements.
Their immutability makes them suitable for representing fixed sets of data, and their unpacking
capabilities make them convenient for passing around multiple values.

Key takeaways:
- Tuples are created with parentheses: (1, 2, 3)
- Tuples are immutable (cannot be modified after creation)
- Access elements using indexing: tuple[0]
- Unpack tuples into variables: x, y, z = coordinates
- Use type annotations to document expected tuple structure
- Tuples have few methods due to immutability: count() and index()
- Tuples can be used as dictionary keys (unlike lists)
- Choose tuples over lists when the data shouldn't change

In the next section, we'll explore lists in detail, which are similar to tuples but mutable,
offering more flexibility but requiring more care to use correctly.
"""
