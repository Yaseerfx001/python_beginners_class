"""
# Lists in Python
# Prepared by Jason & Joseph

"Lists are the shapeshifters of Python - their form is never fixed, 
their elements born and slain at the programmer's whim. With every append 
and pop, they writhe and transform like a digital chimera." 
- From 'Mutable Horrors: A Programmer's Grimoire'

## INTRODUCTION TO LISTS

A list is an ordered, mutable collection of elements. Unlike tuples, which we covered earlier,
lists can be modified after creation, making them flexible for storing and manipulating data.

Think of a list as a container that can hold multiple items of different types, like a shopping
list where you can add, remove, or change items as needed.

### Creating Lists

Lists are created by enclosing elements in square brackets [], separated by commas.

```python
# Empty list
empty_list: list = []

# List with elements of the same type
numbers: list = [1, 2, 3, 4, 5]

# List with mixed data types
mixed: list = [1, "Hello", 3.14, True]

# Nested lists
matrix: list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Creating a list from other iterables
list_from_string: list = list("Hello")  # ['H', 'e', 'l', 'l', 'o']
list_from_range: list = list(range(5))  # [0, 1, 2, 3, 4]
```

### Accessing List Elements

You can access list elements using indexing, just like with strings and tuples:

```python
fruits: list = ["apple", "banana", "cherry", "date", "elderberry"]

# Positive indexing (starts at 0)
first_fruit: str = fruits[0]  # "apple"
third_fruit: str = fruits[2]  # "cherry"

# Negative indexing (counts from the end)
last_fruit: str = fruits[-1]  # "elderberry"
second_last: str = fruits[-2]  # "date"
```

Lists also support slicing, which allows you to extract a portion of the list:

```python
fruits: list = ["apple", "banana", "cherry", "date", "elderberry"]

# Slicing [start:end] (end not included)
first_three: list = fruits[0:3]  # ["apple", "banana", "cherry"]
middle: list = fruits[1:4]       # ["banana", "cherry", "date"]

# Omitting start or end
from_beginning: list = fruits[:3]  # ["apple", "banana", "cherry"]
to_end: list = fruits[2:]          # ["cherry", "date", "elderberry"]

# With step [start:end:step]
every_other: list = fruits[::2]    # ["apple", "cherry", "elderberry"]
reversed_list: list = fruits[::-1]  # ["elderberry", "date", "cherry", "banana", "apple"]
```

## MUTABILITY: THE KEY FEATURE OF LISTS

Unlike tuples, lists are mutable, meaning they can be modified after creation. This allows you to:
1. Change existing elements
2. Add new elements
3. Remove elements
4. Reorder elements

Let's see how these operations work:

### Changing Existing Elements

```python
fruits: list = ["apple", "banana", "cherry"]

# Change the second element
fruits[1] = "blueberry"

print(fruits)  # ["apple", "blueberry", "cherry"]
```

### Adding Elements

```python
fruits: list = ["apple", "banana", "cherry"]

# Add to the end of the list
fruits.append("date")
print(fruits)  # ["apple", "banana", "cherry", "date"]

# Insert at a specific position
fruits.insert(1, "apricot")  # Insert at index 1
print(fruits)  # ["apple", "apricot", "banana", "cherry", "date"]

# Extend with another list
more_fruits: list = ["elderberry", "fig"]
fruits.extend(more_fruits)
print(fruits)  # ["apple", "apricot", "banana", "cherry", "date", "elderberry", "fig"]

# Concatenate lists with +
even_more: list = fruits + ["grape", "honeydew"]
print(even_more)  # ["apple", "apricot", "banana", "cherry", "date", "elderberry", "fig", "grape", "honeydew"]
```

### Removing Elements

```python
fruits: list = ["apple", "banana", "cherry", "date", "elderberry"]

# Remove by value (first occurrence)
fruits.remove("cherry")
print(fruits)  # ["apple", "banana", "date", "elderberry"]

# Remove by index and get the value
removed_fruit: str = fruits.pop(1)  # Removes and returns "banana"
print(removed_fruit)  # "banana"
print(fruits)         # ["apple", "date", "elderberry"]

# Remove the last element
last_fruit: str = fruits.pop()  # No index means remove from the end
print(last_fruit)  # "elderberry"
print(fruits)      # ["apple", "date"]

# Clear the entire list
fruits.clear()
print(fruits)  # []
```

### Reordering Elements

```python
numbers: list = [3, 1, 4, 1, 5, 9, 2, 6]

# Sort in-place (ascending)
numbers.sort()
print(numbers)  # [1, 1, 2, 3, 4, 5, 6, 9]

# Reverse in-place
numbers.reverse()
print(numbers)  # [9, 6, 5, 4, 3, 2, 1, 1]
```

## TYPE ANNOTATIONS FOR LISTS

Python's type hints allow you to specify the expected types of list elements:

```python
from typing import List

# List of specific type
numbers: List[int] = [1, 2, 3, 4, 5]

# List of mixed types
mixed: List[object] = [1, "hello", 3.14]

# Nested lists
matrix: List[List[int]] = [[1, 2, 3], [4, 5, 6]]

# Union types (elements can be one of multiple types)
from typing import Union
scores: List[Union[int, float]] = [98, 87.5, 92, 76.5, 95]
```

### Warning About Missing Commas

When creating a list of strings, missing commas can lead to unexpected results:

```python
# Missing comma - Python joins the strings!
names_bad: List[str] = ["John" "Doe", "Jane", "Smith"]
print(names_bad)  # ["JohnDoe", "Jane", "Smith"]

# Correct way with commas
names_good: List[str] = ["John", "Doe", "Jane", "Smith"]
print(names_good)  # ["John", "Doe", "Jane", "Smith"]
```

This happens because Python concatenates adjacent string literals in code. Always double-check your commas!

## THE LEN FUNCTION

The built-in `len()` function returns the number of elements in a sequence like a list, tuple, or string.

```python
# Length of a list
fruits: list = ["apple", "banana", "cherry"]
num_fruits: int = len(fruits)
print(num_fruits)  # 3

# Length of a tuple
coordinates: tuple = (10, 20, 30)
num_coords: int = len(coordinates)
print(num_coords)  # 3

# Length of a string
message: str = "Hello, World!"
num_chars: int = len(message)
print(num_chars)  # 13
```

The len() function is incredibly useful for:
- Checking if a list is empty: `if len(my_list) == 0:` or simply `if not my_list:`
- Iterating through indices: `for i in range(len(my_list)):`
- Getting the last index: `last_index = len(my_list) - 1`

## LIST METHODS

Lists in Python come with many built-in methods that allow you to manipulate them in various ways.
Let's look at some of the most commonly used methods:

### Accessing Items

1. **index(value, [start, [end]])**: Returns the index of the first occurrence of a value
   ```python
   fruits: list = ["apple", "banana", "cherry", "banana", "date"]
   banana_index: int = fruits.index("banana")
   print(banana_index)  # 1
   
   # Find the next occurrence, starting from index 2
   next_banana: int = fruits.index("banana", 2)
   print(next_banana)  # 3
   ```

2. **count(value)**: Returns the number of occurrences of a value
   ```python
   numbers: list = [1, 2, 3, 1, 4, 1, 5]
   count_of_1: int = numbers.count(1)
   print(count_of_1)  # 3
   ```

### Adding Items

1. **append(item)**: Adds an item to the end of the list
   ```python
   fruits: list = ["apple", "banana"]
   fruits.append("cherry")
   print(fruits)  # ["apple", "banana", "cherry"]
   ```

2. **extend(iterable)**: Adds all items from an iterable to the end of the list
   ```python
   fruits: list = ["apple", "banana"]
   more_fruits: list = ["cherry", "date"]
   fruits.extend(more_fruits)
   print(fruits)  # ["apple", "banana", "cherry", "date"]
   ```

3. **insert(index, item)**: Inserts an item at the specified index
   ```python
   fruits: list = ["apple", "cherry"]
   fruits.insert(1, "banana")  # Insert at index 1
   print(fruits)  # ["apple", "banana", "cherry"]
   ```

### Removing Items

1. **remove(value)**: Removes the first occurrence of a value
   ```python
   fruits: list = ["apple", "banana", "cherry", "banana"]
   fruits.remove("banana")  # Removes the first "banana"
   print(fruits)  # ["apple", "cherry", "banana"]
   ```

2. **pop([index])**: Removes and returns the item at the specified index (or the last item if no index is provided)
   ```python
   fruits: list = ["apple", "banana", "cherry"]
   
   # Remove and return the last item
   last_fruit: str = fruits.pop()
   print(last_fruit)  # "cherry"
   print(fruits)      # ["apple", "banana"]
   
   # Remove and return the item at index 0
   first_fruit: str = fruits.pop(0)
   print(first_fruit)  # "apple"
   print(fruits)       # ["banana"]
   ```

3. **clear()**: Removes all items from the list
   ```python
   fruits: list = ["apple", "banana", "cherry"]
   fruits.clear()
   print(fruits)  # []
   ```

## EXTENDED LIST METHODS

Beyond the basic methods, there are several other useful list methods:

### Sorting and Reversing

1. **sort([key=None, reverse=False])**: Sorts the list in place
   ```python
   # Simple sorting
   numbers: list = [3, 1, 4, 1, 5, 9, 2]
   numbers.sort()
   print(numbers)  # [1, 1, 2, 3, 4, 5, 9]
   
   # Sorting in descending order
   numbers.sort(reverse=True)
   print(numbers)  # [9, 5, 4, 3, 2, 1, 1]
   
   # Sorting with a key function
   words: list = ["apple", "Banana", "cherry", "Date"]
   words.sort(key=str.lower)  # Case-insensitive sort
   print(words)  # ["apple", "Banana", "cherry", "Date"]
   ```

2. **sorted(iterable, [key=None, reverse=False])**: Returns a new sorted list
   ```python
   numbers: list = [3, 1, 4, 1, 5, 9, 2]
   
   # Create a new sorted list without modifying the original
   sorted_numbers: list = sorted(numbers)
   print(sorted_numbers)  # [1, 1, 2, 3, 4, 5, 9]
   print(numbers)         # [3, 1, 4, 1, 5, 9, 2] (unchanged)
   ```

3. **reverse()**: Reverses the list in place
   ```python
   fruits: list = ["apple", "banana", "cherry"]
   fruits.reverse()
   print(fruits)  # ["cherry", "banana", "apple"]
   ```

4. **reversed(sequence)**: Returns a reverse iterator
   ```python
   fruits: list = ["apple", "banana", "cherry"]
   
   # Create a reversed iterator
   reversed_fruits = reversed(fruits)
   
   # Convert to list to see the elements
   reversed_list: list = list(reversed_fruits)
   print(reversed_list)  # ["cherry", "banana", "apple"]
   print(fruits)         # ["apple", "banana", "cherry"] (unchanged)
   ```

### Other Useful Methods

1. **copy()**: Returns a shallow copy of the list
   ```python
   original: list = [1, 2, 3]
   copy_of_list: list = original.copy()
   
   # Modifying the copy doesn't affect the original
   copy_of_list.append(4)
   print(copy_of_list)  # [1, 2, 3, 4]
   print(original)      # [1, 2, 3]
   ```

2. **count(value)**: Returns the number of occurrences of a value
   ```python
   numbers: list = [1, 2, 3, 1, 4, 1, 5]
   count_of_1: int = numbers.count(1)
   print(count_of_1)  # 3
   ```

3. **clear()**: Removes all items from the list
   ```python
   fruits: list = ["apple", "banana", "cherry"]
   fruits.clear()
   print(fruits)  # []
   ```

## PRACTICAL EXAMPLES

### Example 1: To-Do List Application

```python
# Initialize an empty to-do list
todos: list = []

# Function to add a task
def add_task(task: str) -> None:
    todos.append(task)
    print(f"Task '{task}' added.")

# Function to view all tasks
def view_tasks() -> None:
    if not todos:
        print("No tasks in the list.")
    else:
        print("To-Do List:")
        for i, task in enumerate(todos, 1):
            print(f"{i}. {task}")

# Function to mark a task as complete (remove it)
def complete_task(task_number: int) -> None:
    if 1 <= task_number <= len(todos):
        completed_task: str = todos.pop(task_number - 1)
        print(f"Task '{completed_task}' marked as complete.")
    else:
        print("Invalid task number.")

# Example usage
add_task("Buy groceries")
add_task("Call dentist")
add_task("Finish homework")
view_tasks()
complete_task(2)  # Complete "Call dentist"
view_tasks()
```

### Example 2: Student Grades Tracker

```python
# Initialize lists to track students and grades
students: list = []
grades: list = []

# Function to add a student and their grade
def add_student(name: str, grade: float) -> None:
    students.append(name)
    grades.append(grade)
    print(f"Added {name} with grade {grade}.")

# Function to get a student's grade
def get_grade(name: str) -> float:
    if name in students:
        index: int = students.index(name)
        return grades[index]
    else:
        return -1  # Indicates student not found

# Function to calculate the class average
def calculate_average() -> float:
    if not grades:
        return 0
    return sum(grades) / len(grades)

# Function to display all students and grades
def display_all() -> None:
    if not students:
        print("No students added yet.")
    else:
        print("Student Grades:")
        for i in range(len(students)):
            print(f"{students[i]}: {grades[i]}")
        print(f"Class Average: {calculate_average():.2f}")

# Example usage
add_student("Alice", 92.5)
add_student("Bob", 85.0)
add_student("Charlie", 78.5)
add_student("Diana", 95.0)
display_all()

# Get a specific student's grade
student_name: str = "Charlie"
student_grade: float = get_grade(student_name)
if student_grade >= 0:
    print(f"{student_name}'s grade is {student_grade}")
else:
    print(f"Student '{student_name}' not found.")
```

### Example 3: Shopping Cart

```python
# Initialize lists for items and prices
cart_items: list = []
cart_prices: list = []

# Function to add an item to the cart
def add_to_cart(item: str, price: float) -> None:
    cart_items.append(item)
    cart_prices.append(price)
    print(f"Added {item} (${price:.2f}) to cart.")

# Function to remove an item from the cart
def remove_from_cart(item: str) -> bool:
    if item in cart_items:
        index: int = cart_items.index(item)
        cart_items.pop(index)
        cart_prices.pop(index)
        print(f"Removed {item} from cart.")
        return True
    else:
        print(f"{item} not found in cart.")
        return False

# Function to calculate the total price
def calculate_total() -> float:
    return sum(cart_prices)

# Function to display the cart
def display_cart() -> None:
    if not cart_items:
        print("Your cart is empty.")
    else:
        print("Shopping Cart:")
        for i in range(len(cart_items)):
            print(f"{i+1}. {cart_items[i]} - ${cart_prices[i]:.2f}")
        print(f"Total: ${calculate_total():.2f}")

# Example usage
add_to_cart("Laptop", 999.99)
add_to_cart("Mouse", 24.50)
add_to_cart("Keyboard", 45.75)
display_cart()

remove_from_cart("Mouse")
display_cart()
```

## CONCLUSION

Lists are one of the most versatile and commonly used data structures in Python. Their mutable
nature makes them perfect for situations where your data needs to change, grow, or be reordered.

Key takeaways:
- Lists are created with square brackets: [1, 2, 3]
- Lists are mutable (can be modified after creation)
- Access elements using indexing: list[0]
- Use methods like append(), extend(), insert(), remove(), and pop() to modify lists
- The len() function returns the number of elements in a list
- Lists can be sorted and reversed using sort() and reverse() methods
- Use type annotations to document expected list structures
- Be careful with missing commas, especially when creating lists of strings

In future lessons, we'll explore more advanced list operations, such as list comprehensions,
and learn about other data structures like dictionaries that complement lists in Python programming.
"""
