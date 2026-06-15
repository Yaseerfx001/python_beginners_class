"""
# Extended List Methods in Python
# Prepared by Jason & Joseph

"The Saints tell us that if we have true devotion to the Mother of God, 
we shall assuredly be saved." - From 'A Year with the Saints' (January)

## INTRODUCTION TO EXTENDED LIST METHODS

In the previous lesson, we covered the basics of lists and some common methods. In this lesson,
we'll dive deeper into more advanced list methods and operations that will help you work
with lists more effectively.

Let's start by recapping the list methods we've learned so far:

1. **Adding items**: append(), extend(), insert()
2. **Removing items**: remove(), pop(), clear()
3. **Finding items**: index(), count()
4. **Reordering**: sort(), reverse()

Now, let's explore some more advanced operations and methods.

## SORTING LISTS

Python provides powerful ways to sort lists, both in-place and by creating new sorted copies.

### In-place Sorting with list.sort()

The sort() method sorts the list in-place, which means it modifies the original list:

```python
# Sorting numbers
numbers: list = [3, 1, 4, 1, 5, 9, 2, 6]
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]

# Sorting strings (alphabetical order)
fruits: list = ["banana", "apple", "cherry", "date"]
fruits.sort()
print(fruits)  # ["apple", "banana", "cherry", "date"]

# Sorting in descending order
numbers: list = [3, 1, 4, 1, 5, 9, 2, 6]
numbers.sort(reverse=True)
print(numbers)  # [9, 6, 5, 4, 3, 2, 1, 1]
```

### Sorting with Key Functions

The sort() method accepts a key parameter that specifies a function to be called on each
list element prior to making comparisons. This allows for custom sorting logic:

```python
# Sort strings by length
words: list = ["apple", "banana", "cherry", "date", "elderberry"]
words.sort(key=len)
print(words)  # ["date", "apple", "cherry", "banana", "elderberry"]

# Sort strings case-insensitively
mixed_case: list = ["Apple", "banana", "Cherry", "date"]
mixed_case.sort(key=str.lower)
print(mixed_case)  # ["Apple", "banana", "Cherry", "date"]

# Sort numbers by their absolute value
numbers: list = [3, -1, 4, -2, 5, -9]
numbers.sort(key=abs)
print(numbers)  # [-1, -2, 3, 4, 5, -9]
```

### Creating a New Sorted List with sorted()

The sorted() function creates a new sorted list, leaving the original list unchanged:

```python
original: list = [3, 1, 4, 1, 5, 9]
sorted_list: list = sorted(original)

print(original)     # [3, 1, 4, 1, 5, 9] (unchanged)
print(sorted_list)  # [1, 1, 3, 4, 5, 9]

# sorted() also accepts key and reverse parameters
desc_sorted: list = sorted(original, reverse=True)
print(desc_sorted)  # [9, 5, 4, 3, 1, 1]

# sorted() works with any iterable, not just lists
word: str = "python"
sorted_chars: list = sorted(word)
print(sorted_chars)  # ['h', 'n', 'o', 'p', 't', 'y']
```

## REVERSING LISTS

Python provides two ways to reverse a list:

### In-place Reversal with list.reverse()

The reverse() method reverses the elements of the list in-place:

```python
fruits: list = ["apple", "banana", "cherry"]
fruits.reverse()
print(fruits)  # ["cherry", "banana", "apple"]
```

### Creating a Reversed Iterator with reversed()

The reversed() function returns a reverse iterator, which you can convert to a list:

```python
numbers: list = [1, 2, 3, 4, 5]
reversed_iter = reversed(numbers)

# Convert the iterator to a list to see the elements
reversed_list: list = list(reversed_iter)
print(reversed_list)  # [5, 4, 3, 2, 1]
print(numbers)        # [1, 2, 3, 4, 5] (unchanged)

# You can also use a reversed iterator directly in a loop
for num in reversed(numbers):
    print(num, end=" ")  # 5 4 3 2 1
```

## ADVANCED LIST SLICING

List slicing is a powerful feature that allows you to extract portions of a list or
modify multiple elements at once.

### Basic Slicing Review

```python
numbers: list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Extract a slice [start:end]
first_five: list = numbers[0:5]  # [0, 1, 2, 3, 4]
middle: list = numbers[3:7]      # [3, 4, 5, 6]

# Omitting start or end
from_beginning: list = numbers[:5]  # [0, 1, 2, 3, 4]
to_end: list = numbers[7:]          # [7, 8, 9]

# Negative indices
last_three: list = numbers[-3:]    # [7, 8, 9]
except_last_two: list = numbers[:-2]  # [0, 1, 2, 3, 4, 5, 6, 7]
```

### Slicing with Step

The slice syntax also accepts a step parameter: [start:end:step]

```python
numbers: list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Every second element
even_indices: list = numbers[0::2]  # [0, 2, 4, 6, 8]
odd_indices: list = numbers[1::2]   # [1, 3, 5, 7, 9]

# Every third element, starting from the second
sample: list = numbers[1:9:3]  # [1, 4, 7]

# Negative step (backwards)
reversed_list: list = numbers[::-1]  # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
reverse_evens: list = numbers[::-2]  # [9, 7, 5, 3, 1]
```

### Using the Slice Constructor

Python also provides a slice() constructor that creates a slice object, which can be
reused multiple times:

```python
numbers: list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Create a slice object
even_slice = slice(0, None, 2)  # From index 0 to the end, step 2

# Apply the slice to different lists
print(numbers[even_slice])  # [0, 2, 4, 6, 8]

fruits: list = ["apple", "banana", "cherry", "date", "elderberry"]
print(fruits[even_slice])  # ["apple", "cherry", "elderberry"]

# Another example
middle_three = slice(2, 5)
print(numbers[middle_three])  # [2, 3, 4]
print(fruits[middle_three])   # ["cherry", "date", "elderberry"]
```

### Modifying Lists with Slicing

You can also use slicing to modify multiple elements at once:

```python
numbers: list = [0, 1, 2, 3, 4, 5]

# Replace a slice with new values
numbers[1:4] = [10, 20, 30]
print(numbers)  # [0, 10, 20, 30, 4, 5]

# Insert elements without removing any
numbers[2:2] = [15, 16]
print(numbers)  # [0, 10, 15, 16, 20, 30, 4, 5]

# Remove elements by replacing with an empty list
numbers[3:6] = []
print(numbers)  # [0, 10, 15, 4, 5]

# Replace multiple elements with a single element
numbers[1:3] = [99]
print(numbers)  # [0, 99, 4, 5]
```

## LIST COMPREHENSIONS (PREVIEW)

Although we'll cover list comprehensions in more detail in future lessons, here's a
preview of this powerful feature that allows you to create lists using a compact syntax:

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

This is just a glimpse of what list comprehensions can do. We'll explore them more thoroughly later.

## PRACTICAL EXAMPLES

Let's apply these advanced list methods to some practical examples:

### Example 1: Finding Unique Elements

```python
# Find unique elements in a list
numbers: list = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]

# Method 1: Using a set (removes duplicates) and then converting back to a list
unique_numbers: list = list(set(numbers))
print(unique_numbers)  # Note: Order is not preserved with this method

# Method 2: Using a loop and a new list
unique_list: list = []
for num in numbers:
    if num not in unique_list:
        unique_list.append(num)
print(unique_list)  # Order is preserved with this method
```

### Example 2: List Filtering

```python
# Filter a list based on a condition
scores: list = [95, 78, 62, 87, 55, 91, 73, 88, 45, 98]

# Get passing scores (>= 70)
passing_scores: list = []
for score in scores:
    if score >= 70:
        passing_scores.append(score)
print(passing_scores)  # [95, 78, 87, 91, 73, 88, 98]

# Get scores by grade
a_grades: list = []  # 90-100
b_grades: list = []  # 80-89
c_grades: list = []  # 70-79
d_grades: list = []  # 60-69
f_grades: list = []  # 0-59

for score in scores:
    if score >= 90:
        a_grades.append(score)
    elif score >= 80:
        b_grades.append(score)
    elif score >= 70:
        c_grades.append(score)
    elif score >= 60:
        d_grades.append(score)
    else:
        f_grades.append(score)

print("A grades:", a_grades)  # [95, 91, 98]
print("B grades:", b_grades)  # [87, 88]
print("C grades:", c_grades)  # [78, 73]
print("D grades:", d_grades)  # [62]
print("F grades:", f_grades)  # [55, 45]
```

### Example 3: Custom Sorting

```python
# Sort a list of student records by different criteria
students: list = [
    {"name": "Alice", "grade": 92, "age": 20},
    {"name": "Bob", "grade": 85, "age": 19},
    {"name": "Charlie", "grade": 92, "age": 22},
    {"name": "Diana", "grade": 78, "age": 20},
    {"name": "Eve", "grade": 85, "age": 18}
]

# Sort by name
students_by_name: list = sorted(students, key=lambda student: student["name"])
print("Sorted by name:")
for student in students_by_name:
    print(f"{student['name']}: Grade {student['grade']}, Age {student['age']}")

# Sort by grade (descending), then by age (ascending) for ties
def sort_key(student):
    return (-student["grade"], student["age"])

students_by_grade_age: list = sorted(students, key=sort_key)
print("\nSorted by grade (descending) and age (ascending):")
for student in students_by_grade_age:
    print(f"{student['name']}: Grade {student['grade']}, Age {student['age']}")
```

### Example 4: Working with Nested Lists

```python
# Working with a matrix (2D list)
matrix: list = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Access elements
print(matrix[1][2])  # 6 (row 1, column 2)

# Calculate the sum of each row
row_sums: list = []
for row in matrix:
    row_sums.append(sum(row))
print("Row sums:", row_sums)  # [6, 15, 24]

# Calculate the sum of each column
col_sums: list = []
for col_idx in range(len(matrix[0])):
    column_sum: int = 0
    for row_idx in range(len(matrix)):
        column_sum += matrix[row_idx][col_idx]
    col_sums.append(column_sum)
print("Column sums:", col_sums)  # [12, 15, 18]

# Transpose the matrix (swap rows and columns)
transposed: list = []
for col_idx in range(len(matrix[0])):
    new_row: list = []
    for row_idx in range(len(matrix)):
        new_row.append(matrix[row_idx][col_idx])
    transposed.append(new_row)
print("Transposed matrix:", transposed)  # [[1, 4, 7], [2, 5, 8], [3, 6, 9]]
```

## BEST PRACTICES FOR WORKING WITH LISTS

1. **Choose the right method for the job**:
   - Use append() for adding single items
   - Use extend() for adding multiple items
   - Use insert() only when position matters
   - Use sorted() when you need to keep the original list intact
   - Use sort() when you can modify the original list

2. **Be careful with mutable default arguments**:
   ```python
   # Problematic function (the default list is created once)
   def add_to_list(item, my_list=[]):
       my_list.append(item)
       return my_list
   
   # Better approach (create a new list each time)
   def add_to_list_better(item, my_list=None):
       if my_list is None:
           my_list = []
       my_list.append(item)
       return my_list
   ```

3. **Use list comprehensions for simple transformations**:
   ```python
   # Instead of:
   squares: list = []
   for x in range(10):
       squares.append(x**2)
   
   # Use a list comprehension:
   squares: list = [x**2 for x in range(10)]
   ```

4. **Check if a list is empty properly**:
   ```python
   my_list: list = []
   
   # Pythonic way (uses the fact that empty lists are falsy)
   if not my_list:
       print("List is empty")
   
   # Equivalent but less Pythonic
   if len(my_list) == 0:
       print("List is empty")
   ```

5. **Use enumerate() when you need both index and value**:
   ```python
   fruits: list = ["apple", "banana", "cherry"]
   
   # Less Pythonic
   for i in range(len(fruits)):
       print(f"{i+1}. {fruits[i]}")
   
   # More Pythonic
   for i, fruit in enumerate(fruits, 1):  # Start counting from 1
       print(f"{i}. {fruit}")
   ```

6. **Be aware of list aliasing (references)**:
   ```python
   # This creates two names for the same list
   original: list = [1, 2, 3]
   alias: list = original  # Both variables refer to the same list
   
   alias.append(4)
   print(original)  # [1, 2, 3, 4] (changed because alias modified the same list)
   
   # To create a separate copy, use copy() or slicing
   copy_of_list: list = original.copy()  # or original[:]
   ```

## CONCLUSION

In this lesson, we've explored the extended methods and operations available for Python lists.
We've covered sorting, reversing, advanced slicing, and previewed list comprehensions. These
tools allow you to manipulate lists in powerful and efficient ways.

Key takeaways:
- Use sort() for in-place sorting and sorted() for creating a new sorted list
- Both sorting methods accept a key function for custom sorting logic
- Use reverse() for in-place reversal and reversed() for creating a reversed iterator
- Advanced slicing allows you to extract, modify, or delete portions of a list
- The slice constructor creates reusable slice objects
- List comprehensions provide a concise way to create lists based on existing ones
- Be aware of list aliasing (multiple references to the same list)

With these techniques, you can handle complex list operations efficiently and write more
elegant Python code. In future lessons, we'll explore even more advanced topics, including
list comprehensions in detail and other data structures that complement lists.
"""
