"""
# Advanced List Methods in Python
# Prepared by Jason & Joseph

"If you seek patience, you will find no better example than the cross." 
- From 'A Year with the Saints' (March)

## ADVANCED LIST SLICING

In the previous lesson, we explored basic list slicing. Now, let's dive deeper into more 
advanced slicing techniques that can make your code more concise and powerful.

### Review of Basic Slicing

The basic syntax for slicing is `list[start:end]`, which creates a new list containing 
elements from index `start` up to (but not including) index `end`:

```python
numbers: list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Basic slice [start:end]
subset: list = numbers[2:6]  # [2, 3, 4, 5]
```

### Slicing with the Step Parameter

Adding a third parameter to the slice, `list[start:end:step]`, allows you to take elements 
with a specific step size:

```python
numbers: list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Every second element
evens: list = numbers[0::2]  # [0, 2, 4, 6, 8]
odds: list = numbers[1::2]   # [1, 3, 5, 7, 9]

# Every third element
by_three: list = numbers[::3]  # [0, 3, 6, 9]

# Negative step (reverse direction)
reverse: list = numbers[::-1]  # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

# Every second element, in reverse
reverse_evens: list = numbers[::-2]  # [9, 7, 5, 3, 1]
```

### Using the Slice Constructor

Python provides a `slice` object that you can create once and reuse with different lists:

```python
numbers: list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
words: list = ["apple", "banana", "cherry", "date", "elderberry", "fig"]

# Create a slice object
first_half = slice(None, len(numbers)//2)  # From start to middle
second_half = slice(len(numbers)//2, None)  # From middle to end

# Apply to different lists
print(numbers[first_half])  # [0, 1, 2, 3, 4]
print(numbers[second_half])  # [5, 6, 7, 8, 9]

print(words[first_half])  # ["apple", "banana", "cherry"]
print(words[second_half])  # ["date", "elderberry", "fig"]
```

The `slice()` constructor takes the same parameters as the slice notation: `slice(start, end, step)`.

### Modifying Lists with Slices

Slices can also be used on the left side of an assignment to modify multiple elements at once:

```python
numbers: list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Replace a section with new values
numbers[2:5] = [20, 30, 40]
print(numbers)  # [0, 1, 20, 30, 40, 5, 6, 7, 8, 9]

# Replace with a different number of elements
numbers[1:4] = [100, 200]  # Replace 3 elements with 2
print(numbers)  # [0, 100, 200, 40, 5, 6, 7, 8, 9]

# Insert elements without removing any
numbers[2:2] = [300, 400]  # Insert at position 2
print(numbers)  # [0, 100, 300, 400, 200, 40, 5, 6, 7, 8, 9]

# Delete elements by replacing with an empty list
numbers[3:6] = []  # Remove elements at positions 3, 4, 5
print(numbers)  # [0, 100, 300, 5, 6, 7, 8, 9]
```

## MULTILINE STRINGS AND MULTILINE F-STRINGS

Before we dive into string methods, let's explore how to work with multiline strings, which 
are useful for creating documentation, text templates, or any content that spans multiple lines.

### Multiline Strings

In Python, you can create multiline strings using triple quotes (either `'''` or `"""`):

```python
# Multiline string with triple double quotes
multiline_text: str = """This is a string
that spans multiple lines.
    It preserves indentation and line breaks."""

print(multiline_text)
```

Output:
```
This is a string
that spans multiple lines.
    It preserves indentation and line breaks.
```

### Multiline F-Strings

F-strings (formatted string literals) can also span multiple lines using triple quotes:

```python
name: str = "Alice"
age: int = 30
profession: str = "Software Engineer"

# Multiline f-string
profile: str = f"""
Name: {name}
Age: {age}
Profession: {profession}
Years of experience: {age - 22}
"""

print(profile)
```

Output:
```

Name: Alice
Age: 30
Profession: Software Engineer
Years of experience: 8
```

### Practical Uses of Multiline Strings

1. **Documentation and docstrings**:
   ```python
   def calculate_area(radius: float) -> float:
       """
       Calculate the area of a circle.
       
       Args:
           radius: The radius of the circle
           
       Returns:
           The area of the circle
       """
       import math
       return math.pi * radius ** 2
   ```

2. **Text templates**:
   ```python
   def generate_email(name: str, meeting_time: str, location: str) -> str:
       return f"""
       Dear {name},
       
       I would like to schedule a meeting with you on {meeting_time}.
       The meeting will take place at {location}.
       
       Please let me know if this works for you.
       
       Best regards,
       Your Name
       """
   ```

3. **SQL queries**:
   ```python
   query: str = """
   SELECT 
       users.name,
       users.email,
       COUNT(orders.id) as order_count
   FROM 
       users
   LEFT JOIN 
       orders ON users.id = orders.user_id
   GROUP BY 
       users.id
   HAVING 
       order_count > 0
   ORDER BY 
       order_count DESC
   """
   ```

## STRING METHODS: TRANSFORMATIONS

Strings in Python come with a rich set of methods for transforming text. These methods create 
new strings with the transformations applied, as strings are immutable in Python.

### Case Transformations

1. **upper()**: Converts all characters to uppercase
   ```python
   text: str = "Hello, World!"
   upper_text: str = text.upper()
   print(upper_text)  # "HELLO, WORLD!"
   ```

2. **lower()**: Converts all characters to lowercase
   ```python
   text: str = "Hello, World!"
   lower_text: str = text.lower()
   print(lower_text)  # "hello, world!"
   ```

3. **title()**: Converts the first character of each word to uppercase
   ```python
   text: str = "hello world"
   title_text: str = text.title()
   print(title_text)  # "Hello World"
   ```

4. **capitalize()**: Converts the first character to uppercase and the rest to lowercase
   ```python
   text: str = "hello WORLD"
   cap_text: str = text.capitalize()
   print(cap_text)  # "Hello world"
   ```

### String Substitution

1. **replace(old, new, [count])**: Replaces occurrences of a substring
   ```python
   text: str = "Hello, World! Hello, Universe!"
   replaced: str = text.replace("Hello", "Greetings")
   print(replaced)  # "Greetings, World! Greetings, Universe!"
   
   # Replace only the first occurrence
   replaced_once: str = text.replace("Hello", "Greetings", 1)
   print(replaced_once)  # "Greetings, World! Hello, Universe!"
   ```

2. **join(iterable)**: Joins elements of an iterable with the string as separator
   ```python
   words: list = ["Hello", "World", "Python"]
   
   # Join with a space
   text: str = " ".join(words)
   print(text)  # "Hello World Python"
   
   # Join with a comma and space
   csv: str = ", ".join(words)
   print(csv)  # "Hello, World, Python"
   
   # Join with a newline
   lines: str = "\n".join(words)
   print(lines)
   # Hello
   # World
   # Python
   ```

### Cleaning and Trimming

1. **strip([chars])**: Removes leading and trailing characters (spaces by default)
   ```python
   text: str = "  Hello, World!  "
   stripped: str = text.strip()
   print(stripped)  # "Hello, World!"
   
   # Strip specific characters
   text2: str = "...Python..."
   stripped2: str = text2.strip(".")
   print(stripped2)  # "Python"
   ```

2. **lstrip([chars])**: Removes leading characters (from the left)
   ```python
   text: str = "  Hello, World!  "
   left_stripped: str = text.lstrip()
   print(left_stripped)  # "Hello, World!  "
   ```

3. **rstrip([chars])**: Removes trailing characters (from the right)
   ```python
   text: str = "  Hello, World!  "
   right_stripped: str = text.rstrip()
   print(right_stripped)  # "  Hello, World!"
   ```

4. **removeprefix(prefix)**: Removes a prefix string (Python 3.9+)
   ```python
   text: str = "https://www.example.com"
   without_prefix: str = text.removeprefix("https://")
   print(without_prefix)  # "www.example.com"
   ```

5. **removesuffix(suffix)**: Removes a suffix string (Python 3.9+)
   ```python
   filename: str = "document.pdf"
   without_extension: str = filename.removesuffix(".pdf")
   print(without_extension)  # "document"
   ```

## STRING METHODS: TESTS

In addition to transforming strings, Python provides methods to test string properties.

### Testing String Case

1. **isupper()**: Checks if all characters are uppercase
   ```python
   text1: str = "HELLO"
   text2: str = "Hello"
   
   print(text1.isupper())  # True
   print(text2.isupper())  # False
   ```

2. **islower()**: Checks if all characters are lowercase
   ```python
   text1: str = "hello"
   text2: str = "Hello"
   
   print(text1.islower())  # True
   print(text2.islower())  # False
   ```

3. **istitle()**: Checks if the string is titlecased
   ```python
   text1: str = "Hello World"
   text2: str = "Hello world"
   
   print(text1.istitle())  # True
   print(text2.istitle())  # False
   ```

### Finding Substrings

1. **find(sub, [start, [end]])**: Returns the lowest index where the substring is found
   ```python
   text: str = "Hello, World! Hello, Universe!"
   
   # Find the first occurrence
   first_hello: int = text.find("Hello")
   print(first_hello)  # 0
   
   # Find the second occurrence, starting from position 1
   second_hello: int = text.find("Hello", 1)
   print(second_hello)  # 14
   
   # If not found, returns -1
   not_found: int = text.find("Python")
   print(not_found)  # -1
   ```

2. **rfind(sub, [start, [end]])**: Like find(), but returns the highest index
   ```python
   text: str = "Hello, World! Hello, Universe!"
   
   # Find the last occurrence
   last_hello: int = text.rfind("Hello")
   print(last_hello)  # 14
   ```

### Testing String Content

1. **isalpha()**: Checks if all characters are alphabetic
   ```python
   text1: str = "Hello"
   text2: str = "Hello123"
   
   print(text1.isalpha())  # True
   print(text2.isalpha())  # False
   ```

2. **isalnum()**: Checks if all characters are alphanumeric
   ```python
   text1: str = "Hello123"
   text2: str = "Hello 123"
   
   print(text1.isalnum())  # True
   print(text2.isalnum())  # False (contains a space)
   ```

3. **isdigit()**: Checks if all characters are digits
   ```python
   text1: str = "123"
   text2: str = "123a"
   
   print(text1.isdigit())  # True
   print(text2.isdigit())  # False
   ```

4. **isnumeric()**: Checks if all characters are numeric
   ```python
   text1: str = "123"
   text2: str = "½"  # Fraction is considered numeric
   text3: str = "123a"
   
   print(text1.isnumeric())  # True
   print(text2.isnumeric())  # True
   print(text3.isnumeric())  # False
   ```

## PRACTICAL EXAMPLES

Let's apply these string methods to some practical examples:

### Example 1: Name Formatter

```python
def format_name(name: str) -> str:
    """Format a name to ensure proper capitalization."""
    # Strip any leading/trailing whitespace
    name = name.strip()
    
    # Split into parts
    parts: list = name.split()
    
    # Capitalize each part
    formatted_parts: list = []
    for part in parts:
        # Handle hyphenated names
        if "-" in part:
            hyphenated_parts: list = part.split("-")
            formatted_hyphen: str = "-".join(p.capitalize() for p in hyphenated_parts)
            formatted_parts.append(formatted_hyphen)
        else:
            formatted_parts.append(part.capitalize())
    
    # Join back together
    return " ".join(formatted_parts)

# Test the function
names: list = [
    "john smith",
    "JANE DOE",
    "robert-john williams",
    "  mary  ann  PARKER  "
]

for name in names:
    print(f"Original: '{name}'")
    print(f"Formatted: '{format_name(name)}'")
    print()
```

### Example 2: Password Validator

```python
def validate_password(password: str) -> tuple:
    """
    Validate a password and return a tuple: (is_valid, reason)
    
    Requirements:
    - At least 8 characters
    - Contains at least one uppercase letter
    - Contains at least one lowercase letter
    - Contains at least one digit
    - Contains at least one special character
    """
    if len(password) < 8:
        return (False, "Password must be at least 8 characters long")
    
    if not any(char.isupper() for char in password):
        return (False, "Password must contain at least one uppercase letter")
    
    if not any(char.islower() for char in password):
        return (False, "Password must contain at least one lowercase letter")
    
    if not any(char.isdigit() for char in password):
        return (False, "Password must contain at least one digit")
    
    special_chars: str = "!@#$%^&*()-_=+[]{}|;:'\",.<>/?"
    if not any(char in special_chars for char in password):
        return (False, "Password must contain at least one special character")
    
    return (True, "Password is valid")

# Test the function
passwords: list = [
    "abc123",                   # Too short
    "ABCDEFGH",                 # No lowercase, digit, or special character
    "abcdefgh",                 # No uppercase, digit, or special character
    "Abcdefgh",                 # No digit or special character
    "Abcdefg1",                 # No special character
    "Abcdefg!",                 # No digit
    "Abc123!@",                 # Valid
    "SecureP@ssw0rd"            # Valid
]

for password in passwords:
    is_valid, reason = validate_password(password)
    print(f"Password: '{password}'")
    print(f"Valid: {is_valid}")
    if not is_valid:
        print(f"Reason: {reason}")
    print()
```

### Example 3: URL Parser

```python
def parse_url(url: str) -> dict:
    """
    Parse a URL into its components and return a dictionary.
    """
    result: dict = {
        "scheme": "",
        "domain": "",
        "path": "",
        "query": {},
        "fragment": ""
    }
    
    # Extract the scheme (http, https, etc.)
    if "://" in url:
        result["scheme"], url = url.split("://", 1)
    
    # Extract the fragment (part after #)
    if "#" in url:
        url, result["fragment"] = url.split("#", 1)
    
    # Extract the query string (part after ?)
    if "?" in url:
        url, query_string = url.split("?", 1)
        
        # Parse query parameters
        if query_string:
            query_params: list = query_string.split("&")
            for param in query_params:
                if "=" in param:
                    key, value = param.split("=", 1)
                    result["query"][key] = value
                else:
                    result["query"][param] = ""
    
    # Extract domain and path
    if "/" in url:
        result["domain"], result["path"] = url.split("/", 1)
        result["path"] = "/" + result["path"]
    else:
        result["domain"] = url
    
    return result

# Test the function
urls: list = [
    "https://www.example.com",
    "https://api.example.com/v1/users",
    "http://example.com/path/to/page.html?id=123&sort=asc",
    "https://example.com/search?q=python#results"
]

for url in urls:
    parsed: dict = parse_url(url)
    print(f"URL: {url}")
    print(f"Scheme: {parsed['scheme']}")
    print(f"Domain: {parsed['domain']}")
    print(f"Path: {parsed['path']}")
    print(f"Query: {parsed['query']}")
    print(f"Fragment: {parsed['fragment']}")
    print()
```

## CONCLUSION

In this lesson, we've explored advanced list slicing techniques and a comprehensive set of 
string methods for transforming and testing strings. These tools provide powerful ways to 
manipulate collections and text in Python.

Key takeaways:
- Advanced slicing allows you to extract, modify, or delete portions of a list efficiently
- The slice constructor creates reusable slice objects for different collections
- Multiline strings and f-strings are useful for creating documentation and text templates
- String transformation methods create new strings with changes applied
- String testing methods help validate and analyze text content
- Combining these techniques enables you to solve complex problems with concise code

These list and string manipulation skills form a solid foundation for data processing, 
text analysis, and building user interfaces in Python applications.
"""
