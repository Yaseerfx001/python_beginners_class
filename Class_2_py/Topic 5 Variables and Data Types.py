# ==============================================================================
# ||                                                                          ||
# ||  NATIONAL ARTIFICIAL INTELLIGENCE DEVELOPMENT TRAINING (NAIDT)           ||
# ||  Python for Beginners Course                                             ||
# ||  MODULE 1, SECTION 5: Variables and Data Types (Runnable Version)        ||
# ||                                                                          ||
# ==============================================================================

# This file is designed to be executed directly in Python.
# Explanations are provided in comments, followed by live code examples.
# You can run this file to see the output from the print() statements.

# ------------------------------------------------------------------------------
# -- SECTION 5.1: VARIABLES
# ------------------------------------------------------------------------------

# A variable is a named container for storing data.

# --- Variable Naming Rules and Conventions ---
# Rules: Must start with a letter or _, can't start with a number, can only
#        contain a-z, A-Z, 0-9, and _. Case-sensitive.
# Convention: Use 'snake_case' for variables in Python.

# Examples of good, conventional variable names:
print("--- Section 5.1: Variable Naming Examples ---")
first_name: str = "Aisha"
user_age: int = 30
is_logged_in: bool = True
print(first_name)
print(user_age)
print(is_logged_in)

# Invalid names (uncommenting them will cause a SyntaxError):
# 2_users: int = 2
# first-name: str = "Aisha"
# user age: int = 30

# ------------------------------------------------------------------------------
# -- SECTION 5.2: THE IMPORTANCE OF TYPE ANNOTATIONS (TYPE HINTS)
# ------------------------------------------------------------------------------

# Python is dynamically typed, so this is valid:
user_id = 12345

# But using Type Annotations (`: int`) is best practice.
# It does NOT change how Python runs the code, but it helps developers and tools
# like PyCharm understand the code better, which helps prevent bugs.

# Benefits of Type Annotations:
# 1. Readability: Makes it clear what type of data is expected.
# 2. Early Error Detection: PyCharm can warn you about type-related mistakes.
# 3. Better Autocompletion: The IDE gives you more accurate suggestions.

# Example:
# PyCharm knows `student_name` is a string because of the `: str` hint.
# If you type `student_name.` PyCharm will suggest string methods like `.upper()`.
student_name: str = "Fatima"
print("\n--- Section 5.2: Type Annotation Example ---")
# The .upper() method converts the string to uppercase.
print(student_name.upper()) # Output: FATIMA

# ------------------------------------------------------------------------------
# -- SECTION 5.3: DATA TYPES AND THEIR LITERALS
# ------------------------------------------------------------------------------
# A "literal" is the way we write a fixed value in code.

print("\n--- Section 5.3: Data Type Examples ---")

# a) Integer (`int`): whole numbers
student_count: int = 45
print(f"Number of students: {student_count}")

# b) Float (`float`): numbers with decimals
price: float = 99.99
print(f"Price of the item: {price}")

# c) String (`str`): text, in single, double, or triple quotes
trainee_name: str = "Abubakar"
print(f"Name of trainee: {trainee_name}")

# d) Boolean (`bool`): Represents True or False (note the capital letters)
is_enrolled: bool = True
print(f"Is the student enrolled? {is_enrolled}")


# ------------------------------------------------------------------------------
# -- SECTION 5.4: COMMENTS
# ------------------------------------------------------------------------------

# Comments start with a # and are ignored by Python. They are for humans.

# This comment explains the next line of code, which calculates circle area.
radius: float = 5.5
pi_approx: float = 3.14159
area: float = pi_approx * (radius ** 2) # Formula is pi * r^2

print("\n--- Section 5.4: Comments Example ---")
print(f"The area of a circle with radius {radius} is: {area}")

# ------------------------------------------------------------------------------
# -- SECTION 5.5: BUILT-IN FUNCTIONS (print, input, type)
# ------------------------------------------------------------------------------
print("\n--- Section 5.5: Built-in Functions ---")

# a) print(): Displays data to the console. We've been using it!
print("The print() function is used to show output.")


# b) input(): Gets data from the user. It ALWAYS returns a STRING.
# To run the code block below, you must uncomment it.
# Highlight the lines from `print(...)` to `print(...)` and press Ctrl+/ (or Cmd+/ on Mac).
# Run the file and enter your information in the terminal.

# print("\n--- Running input() example ---")
# user_full_name: str = input("Please enter your full name: ")
# print(f"Welcome, {user_full_name}!")
#
# user_age_str: str = input("Please enter your age: ")
# # We must convert the string from input() to an integer to do math.
# user_age_int: int = int(user_age_str)
# age_in_a_decade: int = user_age_int + 10
# print(f"In 10 years, you will be {age_in_a_decade} years old.")


# c) type(): Returns the data type of a variable.
print("\n--- Running type() example ---")
some_data_int: int = 100
print(f"The variable `some_data_int` holds the value {some_data_int}.")
print(type(some_data_int)) # Expected output: <class 'int'>

some_data_str: str = "Hello"
print(f"The variable `some_data_str` holds the value '{some_data_str}'.")
print(type(some_data_str)) # Expected output: <class 'str'>

is_active: bool = False
print(f"The variable `is_active` holds the value {is_active}.")
print(type(is_active)) # Expected output: <class 'bool'>

# ------------------------------------------------------------------------------
# -- PRACTICE QUESTIONS FROM PAST EXAMS
# ------------------------------------------------------------------------------

# 1. From PYTHON BEGINNERS COHORT 23 PAPER TYPE A, Data Types & Variables, Q4:
#    Which of the following is not a data type in Python?
#    a) int, b) float, c) char, d) bool
#    Answer: c) char. Python uses `str` for single characters too.

# 2. From PYTHON BEGINNERS COHORT 23 PAPER B, Data Types & Variables, Q1:
#    What is the data type of `True` in Python?
#    a) int, b) float, c) str, d) bool
#    Answer: d) bool.

# 3. From PYTHON BEGINNERS COHORT 24 PAPER A, Variables & Data Types, Q1:
#    What data type is the following variable `x = '14'`?
#    a) int, b) str, c) bool, d) array
#    Answer: b) str. The quotes make it a string.

# 4. From PYTHON BEGINNERS COHORT 24 PAPER C, Variables, Variable Names and Data Types, Q34:
#    What is the naming convention used in Python?
#    a) Snake Case, b) Camel Case, c) Pascal Case, d) Constant Case
#    Answer: a) Snake Case.

print("\nEnd of Section 5 notes. Congratulations!")

