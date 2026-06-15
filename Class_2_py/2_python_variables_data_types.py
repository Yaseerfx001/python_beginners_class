"""
# Python Variables and Data Types
# Prepared by Jason & Joseph

"The first step toward knowledge is to know that we are ignorant." 
- From 'A Year with the Saints' (February)

## INTRODUCTION TO VARIABLES

In programming, a variable is like a labeled container that holds data. 
Think of it as a box with a name tag where you can store information.

Why do we need variables?
- To store data we want to use later
- To give meaningful names to values
- To make our code more readable and reusable

## CREATING VARIABLES IN PYTHON

In Python, creating a variable is simple:

```python
name = "John"
age = 25
height = 1.75
is_student = True
```

The general syntax is:
```
variable_name = value
```

The equals sign (=) is called the "assignment operator" because it assigns 
a value to a variable.

When Python sees this, it:
1. Creates a space in memory
2. Stores the value in that space
3. Associates the variable name with that memory location

## NAMING VARIABLES

Good variable names are crucial for writing clear, maintainable code.

Rules for variable names in Python:
- Must start with a letter or underscore (_)
- Can contain letters, numbers, and underscores
- Cannot contain spaces or special characters
- Cannot be a Python keyword (like 'if', 'for', 'while', etc.)
- Are case-sensitive (age and Age are different variables)

Naming conventions:
- Use lowercase letters
- Separate words with underscores (snake_case)
- Make names descriptive of what they contain
- Avoid single-letter names except in specific cases (like loop counters)

Good examples:
```python
user_name = "Sarah"
item_count = 42
is_active = True
total_price = 99.99
```

Poor examples:
```python
a = "Sarah"       # Not descriptive
USERNAME = "John" # All caps is typically used for constants
user-name = "Bob" # Hyphens are not allowed
```

## DATA TYPES IN PYTHON

Python has several built-in data types. The most common ones are:

### 1. STRINGS (str)

Strings are sequences of characters, used to represent text.

```python
name: str = "John Doe"
message: str = 'Hello, World!'
multiline: str = """This is a
multi-line string"""
```

Strings can be enclosed in single quotes ('), double quotes ("), or triple quotes (''' or """) 
for multi-line strings.

String literals (examples):
```python
"This is a string"
'This is also a string'
"It's a beautiful day"
'He said, "Hello!"'
```

### 2. INTEGERS (int)

Integers are whole numbers without a decimal point.

```python
age: int = 25
count: int = -10
zero: int = 0
```

Integer literals (examples):
```python
42
-7
0
1_000_000  # Underscores can be used for readability (same as 1000000)
```

### 3. FLOATING-POINT NUMBERS (float)

Floating-point numbers are numbers with a decimal point.

```python
height: float = 1.75
temperature: float = -2.5
pi_approx: float = 3.14159
```

Float literals (examples):
```python
3.14
-0.001
2.0
1e6  # Scientific notation: 1 × 10^6 = 1,000,000
```

### 4. BOOLEANS (bool)

Booleans represent one of two values: True or False.

```python
is_student: bool = True
has_permission: bool = False
```

Boolean literals:
```python
True
False
```

## COMMENTS IN PYTHON

Comments are notes in your code that the computer ignores. They're meant for humans to read.

```python
# This is a single-line comment

"""
This is a
multi-line comment
(actually a string that isn't assigned to anything)
"""

name = "John"  # Comments can also be placed at the end of a line
```

Use comments to:
- Explain why you wrote code a certain way
- Document complex sections of code
- Temporarily disable code during testing

## BUILT-IN FUNCTIONS

Python provides several built-in functions that are always available. 
Here are three essential ones:

### 1. print()

The print() function displays information to the console.

```python
print("Hello, World!")
print(42)
print(True)
print("My name is", name, "and I am", age, "years old")
```

### 2. type()

The type() function tells you what data type a value or variable is.

```python
print(type("Hello"))       # <class 'str'>
print(type(42))           # <class 'int'>
print(type(3.14))         # <class 'float'>
print(type(True))         # <class 'bool'>

name = "John"
print(type(name))         # <class 'str'>
```

### 3. input()

The input() function gets input from the user.

```python
name = input("Enter your name: ")
print("Hello,", name)
```

When this code runs:
1. The computer displays: "Enter your name: "
2. It waits for the user to type something and press Enter
3. Whatever the user typed is stored in the name variable
4. The computer then displays: "Hello, " followed by what the user entered

Note: input() always returns a string, even if the user enters a number.

## PUTTING IT ALL TOGETHER

Let's create a simple program that uses variables, different data types, and built-in functions:

```python
# Get user information
name: str = input("Enter your name: ")
age_str: str = input("Enter your age: ")
age: int = int(age_str)  # Convert the string to an integer
height_str: str = input("Enter your height in meters: ")
height: float = float(height_str)  # Convert the string to a float
is_student_str: str = input("Are you a student? (yes/no): ")
is_student: bool = is_student_str.lower() == "yes"  # Convert to boolean

# Display the information
print("\nYour Information:")
print("Name:", name)
print("Age:", age)
print("Height:", height, "meters")
print("Student:", is_student)

# Display the types
print("\nData Types:")
print("Name is a", type(name))
print("Age is an", type(age))
print("Height is a", type(height))
print("Student status is a", type(is_student))
```

This program:
1. Asks for the user's name, age, height, and student status
2. Stores each piece of information in a variable with the appropriate type
3. Displays the information back to the user
4. Shows the data type of each variable

Remember: Understanding variables and data types is fundamental to programming in any language.
They form the building blocks for more complex structures we'll learn later.
"""
