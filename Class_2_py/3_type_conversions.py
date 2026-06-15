"""
# Python Type Conversions
# Prepared by Jason & Joseph

"Converting between types is like reincarnation - sometimes you lose parts 
of yourself in the process. A floating point becomes an integer, and its 
fractional soul is lost forever." - Digital Transmigration Texts

## UNDERSTANDING TYPE CONVERSIONS

In Python, sometimes we need to convert data from one type to another. This process is 
called "type conversion" or "type casting".

Why do we need type conversions?
- The input() function always returns a string, even if the user enters a number
- Mathematical operations work differently on different types
- Some functions require specific data types as arguments
- We might need to combine different types of data

## COMMON TYPE CONVERSIONS

Python provides built-in functions to convert between data types:

### 1. CONVERTING TO STRINGS (str)

You can convert almost any value to a string using the str() function:

```python
age: int = 25
age_str: str = str(age)  # Converts 25 to "25"

pi: float = 3.14159
pi_str: str = str(pi)    # Converts 3.14159 to "3.14159"

is_student: bool = True
student_str: str = str(is_student)  # Converts True to "True"
```

Use cases for str() conversion:
- Displaying numbers or boolean values to the user
- Combining numbers with strings in a message
- Saving data to a text file

### 2. CONVERTING TO INTEGERS (int)

The int() function converts a value to an integer:

```python
# String to integer
age_str: str = "25"
age: int = int(age_str)  # Converts "25" to 25

# Float to integer (truncates the decimal part)
price: float = 19.99
price_int: int = int(price)  # Converts 19.99 to 19 (not rounded!)

# Boolean to integer
is_active: bool = True
active_int: int = int(is_active)  # True becomes 1
is_closed: bool = False
closed_int: int = int(is_closed)  # False becomes 0
```

Important notes about int() conversion:
- When converting from a float, it truncates (cuts off) the decimal part rather than rounding
- When converting from a string, the string must represent a valid integer
- Converting a boolean: True becomes 1, False becomes 0

These will cause errors:
```python
int("hello")    # Error: can't convert letters to an integer
int("3.14")     # Error: can't convert a string with a decimal point
                # You would need to use float() first, then int()
```

### 3. CONVERTING TO FLOATING-POINT NUMBERS (float)

The float() function converts a value to a floating-point number:

```python
# String to float
height_str: str = "1.75"
height: float = float(height_str)  # Converts "1.75" to 1.75

# Integer to float
count: int = 42
count_float: float = float(count)  # Converts 42 to 42.0

# Boolean to float
is_valid: bool = True
valid_float: float = float(is_valid)  # True becomes 1.0
```

Notes about float() conversion:
- Converting an integer to a float adds a decimal point and zero
- When converting from a string, the string must represent a valid number
- Converting a boolean: True becomes 1.0, False becomes 0.0

### 4. CONVERTING TO BOOLEAN (bool)

The bool() function converts a value to a boolean (True or False):

```python
# Numbers to boolean
zero: int = 0
print(bool(zero))        # False (0 is considered False)

non_zero: int = 42
print(bool(non_zero))    # True (any non-zero number is considered True)

# Strings to boolean
empty: str = ""
print(bool(empty))       # False (an empty string is considered False)

non_empty: str = "hello"
print(bool(non_empty))   # True (any non-empty string is considered True)
```

Rules for bool() conversion:
- Numbers: 0 and 0.0 are False, all other numbers are True
- Strings: Empty string "" is False, all other strings are True
- None is always False
- Empty containers (lists, tuples, etc.) are False, non-empty ones are True

## PRACTICAL EXAMPLES

### Example 1: User Input for Calculations

```python
# Get two numbers from the user and add them
num1_str: str = input("Enter the first number: ")
num2_str: str = input("Enter the second number: ")

# Convert strings to numbers
num1: float = float(num1_str)
num2: float = float(num2_str)

# Perform calculation
sum_result: float = num1 + num2

# Display the result
print(f"The sum of {num1} and {num2} is {sum_result}")
```

Without the conversion, adding the strings would concatenate them instead of performing addition:
```python
# Without conversion
result = "5" + "3"  # This gives "53", not 8!
```

### Example 2: Converting Between Types

```python
# Start with a string representing a decimal number
value_str: str = "42.5"

# Convert to float
value_float: float = float(value_str)  # 42.5

# Convert to integer (truncates decimal)
value_int: int = int(value_float)      # 42

# Convert back to string
result: str = str(value_int)           # "42"

print(f"Original: {value_str}, Type: {type(value_str)}")
print(f"As float: {value_float}, Type: {type(value_float)}")
print(f"As integer: {value_int}, Type: {type(value_int)}")
print(f"Result: {result}, Type: {type(result)}")
```

### Example 3: String to Int to String Conversion for User Display

```python
# User inputs their birth year
birth_year_str: str = input("Enter your birth year: ")

# Convert to integer for calculation
birth_year: int = int(birth_year_str)

# Calculate age (assuming current year is 2025)
current_year: int = 2025
age: int = current_year - birth_year

# Convert age back to string for display
age_str: str = str(age)

# Create message
message: str = "You are " + age_str + " years old."
print(message)

# Alternative using f-strings (more convenient)
print(f"You are {age} years old.")
```

## COMMON PITFALLS AND ERRORS

1. Trying to convert invalid strings:
```python
int("123abc")  # Error: string contains non-numeric characters
float("price: 9.99")  # Error: string isn't a valid number
```

2. Forgetting to convert input:
```python
num1 = input("Enter a number: ")  # Returns a string
num2 = input("Enter another number: ")
result = num1 + num2  # Concatenates strings instead of adding numbers
```

3. Losing precision with int():
```python
price = 19.99
price_int = int(price)  # Becomes 19, losing the cents
```

4. Not handling potential errors:
```python
user_input = input("Enter a number: ")
# What if the user enters "hello" instead of a number?
number = int(user_input)  # This will crash the program if input isn't a valid integer
```

## BEST PRACTICES

1. Always validate user input before converting
2. Use appropriate error handling (try/except) for conversions that might fail
3. Be aware of what information might be lost during conversion (e.g., decimal places when converting float to int)
4. When possible, keep data in its most appropriate type until you need to convert it
5. Use type annotations to make your code more readable and catch potential type errors

Remember: Type conversions are a fundamental part of programming in Python. Understanding when and 
how to convert between types will help you write more robust and error-free code.
"""
