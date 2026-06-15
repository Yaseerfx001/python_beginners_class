"""
# For Loops in Python
# Prepared by Jason & Joseph

"He who knows well how to suffer will enjoy much peace." - Thomas à Kempis

## INTRODUCTION TO FOR LOOPS

In the previous lesson, we introduced for loops with the range constructor. Now, let's dive
deeper into for loops, one of the most powerful and widely used control structures in Python.

A for loop allows you to iterate over a sequence (like a list, tuple, string, or range) and
execute a block of code for each item in the sequence. This makes it perfect for processing
collections of data or repeating actions a specific number of times.

The basic syntax of a for loop is:

```python
for variable in iterable:
    # Code block to execute for each item
```

Where:
- `variable` is a variable that takes the value of each item in the sequence, one at a time
- `iterable` is any Python object that can return its elements one at a time, such as a list, tuple, string, or range
- The indented code block is executed once for each item in the iterable

## ITERATING OVER DIFFERENT TYPES OF SEQUENCES

Python's for loop can work with any iterable object. Let's see how to use it with different types of sequences:

### Iterating Over a List

```python
fruits: list = ["apple", "banana", "cherry", "date"]

for fruit in fruits:
    print(f"I like {fruit}s")
```

Output:
```
I like apples
I like bananas
I like cherrys
I like dates
```

### Iterating Over a Tuple

```python
coordinates: tuple = (10, 20, 30)

for coordinate in coordinates:
    print(f"Coordinate value: {coordinate}")
```

Output:
```
Coordinate value: 10
Coordinate value: 20
Coordinate value: 30
```

### Iterating Over a String

When you iterate over a string, you get each character one at a time:

```python
message: str = "Hello"

for character in message:
    print(f"Character: {character}")
```

Output:
```
Character: H
Character: e
Character: l
Character: l
Character: o
```

### Iterating Over a Dictionary

When you iterate over a dictionary, you get the keys by default:

```python
person: dict = {
    "name": "Alice",
    "age": 30,
    "job": "Engineer"
}

# Iterate over keys
for key in person:
    print(f"Key: {key}, Value: {person[key]}")

# Iterate over key-value pairs
for key, value in person.items():
    print(f"Key: {key}, Value: {value}")
```

Output:
```
Key: name, Value: Alice
Key: age, Value: 30
Key: job, Value: Engineer

Key: name, Value: Alice
Key: age, Value: 30
Key: job, Value: Engineer
```

## COMMON FOR LOOP PATTERNS

Let's explore some common patterns and techniques when using for loops:

### Using range() for Numeric Loops

As we saw in the previous lesson, `range()` is often used with for loops to execute code a specific number of times:

```python
# Print numbers from 1 to 5
for i in range(1, 6):
    print(i)

# Print the 10 times table
for i in range(1, 11):
    print(f"10 x {i} = {10 * i}")
```

### Accessing Items and Indices with enumerate()

The `enumerate()` function adds a counter to an iterable, returning pairs of (index, item):

```python
fruits: list = ["apple", "banana", "cherry", "date"]

for index, fruit in enumerate(fruits):
    print(f"Index {index}: {fruit}")
```

Output:
```
Index 0: apple
Index 1: banana
Index 2: cherry
Index 3: date
```

You can also specify a starting index:

```python
fruits: list = ["apple", "banana", "cherry", "date"]

for index, fruit in enumerate(fruits, start=1):
    print(f"Fruit #{index}: {fruit}")
```

Output:
```
Fruit #1: apple
Fruit #2: banana
Fruit #3: cherry
Fruit #4: date
```

### Iterating Over Multiple Sequences with zip()

The `zip()` function allows you to iterate over multiple sequences simultaneously:

```python
names: list = ["Alice", "Bob", "Charlie"]
ages: list = [25, 30, 35]
jobs: list = ["Engineer", "Doctor", "Artist"]

for name, age, job in zip(names, ages, jobs):
    print(f"{name} is {age} years old and works as a {job}")
```

Output:
```
Alice is 25 years old and works as a Engineer
Bob is 30 years old and works as a Doctor
Charlie is 35 years old and works as a Artist
```

If the sequences have different lengths, `zip()` stops when the shortest sequence is exhausted.

### Building Lists with List Comprehensions

List comprehensions provide a concise way to create lists based on existing lists:

```python
# Create a list of squares from 0 to 9
squares: list = [x**2 for x in range(10)]
print(squares)  # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# Create a list of even numbers from 0 to 20
evens: list = [x for x in range(21) if x % 2 == 0]
print(evens)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

# Convert a list of temperatures from Celsius to Fahrenheit
celsius: list = [0, 10, 20, 30, 40]
fahrenheit: list = [(9/5) * c + 32 for c in celsius]
print(fahrenheit)  # [32.0, 50.0, 68.0, 86.0, 104.0]
```

List comprehensions can often replace for loops when you're building a new list based on an existing sequence.

## CONTROLLING LOOP EXECUTION

Python provides statements to control the flow of loops:

### The break Statement

The `break` statement immediately exits the loop, skipping any remaining iterations:

```python
# Find the first multiple of 7 greater than 50
for num in range(1, 100):
    if num > 50 and num % 7 == 0:
        print(f"First multiple of 7 greater than 50: {num}")
        break  # Exit the loop once found
```

### The continue Statement

The `continue` statement skips the current iteration and moves to the next one:

```python
# Print only odd numbers from 1 to 10
for num in range(1, 11):
    if num % 2 == 0:
        continue  # Skip even numbers
    print(num)
```

Output:
```
1
3
5
7
9
```

### The else Clause

For loops can have an `else` clause that executes after the loop completes normally (i.e., not due to a `break`):

```python
# Check if a number is prime
def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    
    # Check for factors up to the square root of n
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    
    return True

# Print prime numbers between 1 and 20
for num in range(1, 21):
    if is_prime(num):
        print(f"{num} is prime")
```

## NESTED FOR LOOPS

You can place one for loop inside another, creating nested loops. This is useful for working with
multi-dimensional data or generating combinations:

### Working with 2D Lists (Matrices)

```python
# A 3x3 matrix
matrix: list = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Print each element with its position
for row_idx, row in enumerate(matrix):
    for col_idx, element in enumerate(row):
        print(f"Position ({row_idx}, {col_idx}): {element}")
```

### Generating Combinations

```python
# Generate all possible 2-digit combinations for a lock
for first_digit in range(10):
    for second_digit in range(10):
        print(f"Combination: {first_digit}{second_digit}")
```

This would print all combinations from 00 to 99.

### Nested Loops for Pattern Printing

```python
# Print a triangle pattern
rows: int = 5

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()  # Move to the next line after each row
```

Output:
```
*
**
***
****
*****
```

## PRACTICAL EXAMPLES

Let's apply for loops to some practical examples:

### Example 1: Calculating Factorial

```python
def factorial(n: int) -> int:
    """Calculate the factorial of a number."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    result: int = 1
    for i in range(1, n + 1):
        result *= i
    
    return result

# Test the function
for num in range(6):
    print(f"{num}! = {factorial(num)}")
```

Output:
```
0! = 1
1! = 1
2! = 2
3! = 6
4! = 24
5! = 120
```

### Example 2: Finding Common Elements in Lists

```python
def find_common_elements(list1: list, list2: list) -> list:
    """Find elements that appear in both lists."""
    common: list = []
    
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    
    return common

# Test the function
list_a: list = [1, 2, 3, 4, 5, 3, 2]
list_b: list = [3, 4, 5, 6, 7, 3]

common_elements: list = find_common_elements(list_a, list_b)
print(f"Common elements: {common_elements}")  # [3, 4, 5]
```

### Example 3: Word Counter

```python
def count_words(text: str) -> dict:
    """Count the occurrence of each word in a text."""
    # Remove punctuation and convert to lowercase
    for char in ".,!?;:\"'()[]{}":
        text = text.replace(char, "")
    text = text.lower()
    
    # Split into words
    words: list = text.split()
    
    # Count occurrences
    word_counts: dict = {}
    for word in words:
        if word in word_counts:
            word_counts[word] += 1
        else:
            word_counts[word] = 1
    
    return word_counts

# Test the function
sample_text: str = """
Python is an interpreted, high-level, general-purpose programming language.
Python's design philosophy emphasizes code readability with its notable use of significant whitespace.
Python is dynamically typed and garbage-collected.
"""

word_counts: dict = count_words(sample_text)

# Print the word counts in alphabetical order
for word in sorted(word_counts.keys()):
    print(f"'{word}': {word_counts[word]}")
```

## BEST PRACTICES AND TIPS

1. **Use meaningful variable names**:
   ```python
   # Less clear
   for x in lst:
       print(x)
   
   # More clear
   for student in students:
       print(student.name)
   ```

2. **Use enumerate() when you need indices**:
   ```python
   # Less Pythonic
   for i in range(len(fruits)):
       print(f"{i+1}. {fruits[i]}")
   
   # More Pythonic
   for i, fruit in enumerate(fruits, 1):
       print(f"{i}. {fruit}")
   ```

3. **Use list comprehensions for simple transformations**:
   ```python
   # Instead of:
   squares: list = []
   for x in range(10):
       squares.append(x**2)
   
   # Use:
   squares: list = [x**2 for x in range(10)]
   ```

4. **Avoid modifying a list while iterating over it**:
   ```python
   # Problematic - modifies the list during iteration
   numbers: list = [1, 2, 3, 4, 5]
   for num in numbers:
       if num % 2 == 0:
           numbers.remove(num)  # This will cause unexpected behavior
   
   # Better approach
   numbers: list = [1, 2, 3, 4, 5]
   numbers = [num for num in numbers if num % 2 != 0]
   ```

5. **Use zip() for parallel iteration**:
   ```python
   names: list = ["Alice", "Bob", "Charlie"]
   scores: list = [95, 87, 92]
   
   # Instead of:
   for i in range(len(names)):
       print(f"{names[i]}: {scores[i]}")
   
   # Use:
   for name, score in zip(names, scores):
       print(f"{name}: {score}")
   ```

6. **Consider generator expressions for large sequences**:
   ```python
   # List comprehension (creates the whole list in memory)
   sum_of_squares: int = sum([x**2 for x in range(1000000)])
   
   # Generator expression (computes values on-the-fly)
   sum_of_squares: int = sum(x**2 for x in range(1000000))
   ```

## CONCLUSION

For loops are a fundamental and versatile control structure in Python. They provide an elegant
way to iterate over sequences and perform operations on each element. By combining for loops
with other Python features like enumerate(), zip(), list comprehensions, and control statements
like break and continue, you can write concise and efficient code for a wide range of tasks.

Key takeaways:
- For loops iterate over elements in a sequence, one at a time
- They can work with any iterable object (lists, tuples, strings, ranges, dictionaries, etc.)
- The enumerate() function helps you access both indices and values
- The zip() function allows parallel iteration over multiple sequences
- List comprehensions provide a concise way to create lists based on existing sequences
- The break and continue statements give you fine-grained control over loop execution
- Nested for loops are useful for working with multi-dimensional data or generating combinations

In the next lesson, we'll explore while loops, another powerful looping construct in Python.
"""
