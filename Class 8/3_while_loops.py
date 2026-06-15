"""
# While Loops in Python
# Prepared by Jason & Joseph

"While loops are purgatorial cycles where code writhes eternally until a condition grants release. 
A single logical error and your program is damned to an infinite loop, forever churning 
in computational hellfire until the merciful crash of a memory error."
- From 'Infinite Loops: The 9th Circle of Programming Hell'

## INTRODUCTION TO WHILE LOOPS

In the previous lesson, we explored for loops, which are used to iterate over a sequence. 
In this lesson, we'll look at while loops, which provide a different approach to iteration.

A while loop repeatedly executes a block of code as long as a condition remains True. 
Unlike for loops, which iterate over a fixed sequence, while loops continue until a condition 
changes, making them more flexible but also requiring more careful handling.

The basic syntax of a while loop is:

```python
while condition:
    # Code block to execute while condition is True
```

Where:
- `condition` is an expression that evaluates to True or False
- The indented code block is executed repeatedly as long as the condition is True
- The condition is checked before each iteration

## BASIC WHILE LOOP EXAMPLES

Let's start with some simple examples to understand how while loops work:

### Counting Up

```python
# Print numbers from 1 to 5 using a while loop
count: int = 1
while count <= 5:
    print(count)
    count += 1  # Important: increment the counter to eventually end the loop
```

Output:
```
1
2
3
4
5
```

### Counting Down

```python
# Countdown from 5 to 1
count: int = 5
while count > 0:
    print(count)
    count -= 1  # Decrement the counter
print("Blast off!")
```

Output:
```
5
4
3
2
1
Blast off!
```

### User Input Validation

```python
# Keep asking for input until a valid number is entered
valid_input: bool = False
while not valid_input:
    user_input: str = input("Enter a positive number: ")
    if user_input.isdigit() and int(user_input) > 0:
        valid_input = True
        number: int = int(user_input)
        print(f"You entered: {number}")
    else:
        print("That's not a valid positive number. Please try again.")
```

This loop continues to ask for input until the user enters a valid positive number.

## INFINITE LOOPS AND HOW TO AVOID THEM

One of the main risks with while loops is creating an infinite loop, which is a loop that 
never terminates because its condition never becomes False. This can happen if you forget 
to update the variables used in the condition or if the condition is always satisfied.

### Example of an Infinite Loop

```python
# DON'T RUN THIS CODE - it will run forever
count: int = 1
while count <= 5:
    print(count)
    # Oops, forgot to increment count!
```

This loop will print "1" forever because `count` is never updated, so the condition `count <= 5` 
always remains True.

### How to Avoid Infinite Loops

1. **Ensure the condition will eventually become False**:
   - If using a counter, make sure to increment or decrement it
   - If checking a condition, make sure something in the loop can change that condition

2. **Use a safety counter or timeout**:
   ```python
   max_attempts: int = 10
   attempts: int = 0
   
   while attempts < max_attempts:
       # Do something
       attempts += 1
   ```

3. **Add an explicit break condition**:
   ```python
   while True:  # Potentially infinite loop
       user_input: str = input("Enter 'quit' to exit: ")
       if user_input.lower() == 'quit':
           break  # Exit the loop
       # Process the input
   ```

## CONTROLLING WHILE LOOP EXECUTION

Similar to for loops, you can use break, continue, and else clauses with while loops:

### The break Statement

The `break` statement immediately exits the loop, regardless of the condition:

```python
# Find the first multiple of 7 greater than 50
number: int = 1
while True:  # Infinite loop that we'll break out of
    number += 1
    if number > 50 and number % 7 == 0:
        print(f"First multiple of 7 greater than 50: {number}")
        break  # Exit the loop once found
```

### The continue Statement

The `continue` statement skips the rest of the current iteration and moves to the next one:

```python
# Print only odd numbers from 1 to 10
number: int = 0
while number < 10:
    number += 1
    if number % 2 == 0:
        continue  # Skip even numbers
    print(number)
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

While loops can have an `else` clause that executes after the loop completes normally (i.e., not due to a `break`):

```python
# Try to find a number divisible by both 7 and 9 under 100
number: int = 1
while number < 100:
    if number % 7 == 0 and number % 9 == 0:
        print(f"Found it! {number} is divisible by both 7 and 9")
        break
    number += 1
else:
    # This will only execute if the loop completes without a break
    print("No number under 100 is divisible by both 7 and 9")
```

In this case, 63 is divisible by both 7 and 9, so the loop will find it and break.

## WHEN TO USE WHILE LOOPS VS. FOR LOOPS

Both while loops and for loops can often be used to solve the same problems, but each has 
its strengths and is better suited for certain scenarios:

### Use While Loops When:

1. **The number of iterations is unknown**:
   ```python
   # Keep asking for input until the user enters 'quit'
   while True:
       user_input: str = input("Enter a command (or 'quit' to exit): ")
       if user_input.lower() == 'quit':
           break
       # Process the command
   ```

2. **The loop should continue until a condition is met**:
   ```python
   # Keep generating random numbers until a prime number is found
   import random
   
   def is_prime(n: int) -> bool:
       # Implementation of prime check
       if n <= 1:
           return False
       if n <= 3:
           return True
       if n % 2 == 0 or n % 3 == 0:
           return False
       i = 5
       while i * i <= n:
           if n % i == 0 or n % (i + 2) == 0:
               return False
           i += 6
       return True
   
   random_number: int = 0
   while not is_prime(random_number):
       random_number = random.randint(1, 100)
   
   print(f"Found a prime number: {random_number}")
   ```

3. **You need to implement an event loop or game loop**:
   ```python
   # Simple game loop
   game_running: bool = True
   player_health: int = 100
   
   while game_running:
       # Get player action
       action: str = input("Enter action (attack/defend/run): ")
       
       # Process action and update game state
       if action == "attack":
           # Attack logic
           pass
       elif action == "defend":
           # Defend logic
           pass
       elif action == "run":
           print("You ran away!")
           game_running = False
       
       # Check end conditions
       if player_health <= 0:
           print("Game over!")
           game_running = False
   ```

### Use For Loops When:

1. **Iterating over a sequence (list, tuple, string, etc.)**:
   ```python
   fruits: list = ["apple", "banana", "cherry"]
   for fruit in fruits:
       print(fruit)
   ```

2. **The number of iterations is known in advance**:
   ```python
   # Print the first 5 square numbers
   for i in range(1, 6):
       print(f"{i} squared is {i**2}")
   ```

3. **Working with indices or enumerating items**:
   ```python
   names: list = ["Alice", "Bob", "Charlie"]
   for i, name in enumerate(names, 1):
       print(f"Person {i}: {name}")
   ```

4. **Processing each item in a collection once**:
   ```python
   scores: list = [85, 92, 78, 90, 87]
   total: int = 0
   for score in scores:
       total += score
   average: float = total / len(scores)
   print(f"Average score: {average}")
   ```

## PRACTICAL EXAMPLES

Let's apply while loops to some practical examples:

### Example 1: Binary to Decimal Converter

```python
def binary_to_decimal(binary: str) -> int:
    """Convert a binary string to its decimal equivalent."""
    # Validate the input
    for char in binary:
        if char not in '01':
            raise ValueError("Input must be a binary string (containing only 0s and 1s)")
    
    decimal: int = 0
    power: int = 0
    
    # Process the binary string from right to left
    index: int = len(binary) - 1
    while index >= 0:
        if binary[index] == '1':
            decimal += 2 ** power
        power += 1
        index -= 1
    
    return decimal

# Test the function
binary_strings: list = ["1010", "1100", "10101", "11111"]
for binary in binary_strings:
    decimal: int = binary_to_decimal(binary)
    print(f"Binary: {binary}, Decimal: {decimal}")
```

Output:
```
Binary: 1010, Decimal: 10
Binary: 1100, Decimal: 12
Binary: 10101, Decimal: 21
Binary: 11111, Decimal: 31
```

### Example 2: Simple Calculator with a Menu

```python
def calculator() -> None:
    """A simple calculator program with a menu loop."""
    running: bool = True
    
    while running:
        print("\nCalculator Menu:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Quit")
        
        choice: str = input("Enter your choice (1-5): ")
        
        if choice == '5':
            running = False
            print("Goodbye!")
            continue
        
        # Validate the choice
        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice. Please enter a number between 1 and 5.")
            continue
        
        # Get the operands
        try:
            num1: float = float(input("Enter first number: "))
            num2: float = float(input("Enter second number: "))
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
            continue
        
        # Perform the calculation
        if choice == '1':
            result: float = num1 + num2
            operation: str = '+'
        elif choice == '2':
            result: float = num1 - num2
            operation: str = '-'
        elif choice == '3':
            result: float = num1 * num2
            operation: str = '*'
        else:  # choice == '4'
            if num2 == 0:
                print("Error: Division by zero")
                continue
            result: float = num1 / num2
            operation: str = '/'
        
        # Display the result
        print(f"Result: {num1} {operation} {num2} = {result}")

# Run the calculator
calculator()
```

### Example 3: Guessing Game with Limited Attempts

```python
import random

def number_guessing_game() -> None:
    """A simple number guessing game with limited attempts."""
    # Generate a random number between 1 and 100
    secret_number: int = random.randint(1, 100)
    attempts: int = 0
    max_attempts: int = 7
    
    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 100. You have {max_attempts} attempts.")
    
    while attempts < max_attempts:
        # Get user's guess
        try:
            guess_str: str = input("Enter your guess: ")
            guess: int = int(guess_str)
        except ValueError:
            print("Please enter a valid number.")
            continue
        
        # Increment attempts
        attempts += 1
        
        # Check the guess
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts!")
            break
        
        # Inform the user of remaining attempts
        remaining: int = max_attempts - attempts
        if remaining > 0:
            print(f"You have {remaining} attempts remaining.")
    else:
        # This executes if the loop completes without a break
        print(f"Game over! The number was {secret_number}.")

# Run the game
number_guessing_game()
```

## BEST PRACTICES AND TIPS

1. **Always ensure the loop condition can become False**:
   ```python
   # Make sure you update the variables in the condition
   count: int = 1
   while count <= 5:
       print(count)
       count += 1  # Don't forget this!
   ```

2. **Use a break statement for loops with complex exit conditions**:
   ```python
   while True:
       # Complex code here
       if some_complex_condition():
           break
   ```

3. **Consider using a for loop if you know the number of iterations in advance**:
   ```python
   # Instead of:
   i: int = 0
   while i < 10:
       print(i)
       i += 1
   
   # Prefer:
   for i in range(10):
       print(i)
   ```

4. **Use flags to control loop execution when appropriate**:
   ```python
   running: bool = True
   while running:
       # Code here
       if exit_condition:
           running = False
   ```

5. **Add input validation to prevent unexpected behavior**:
   ```python
   while True:
       try:
           number: int = int(input("Enter a positive number: "))
           if number > 0:
               break
           print("The number must be positive.")
       except ValueError:
           print("That's not a valid number.")
   ```

6. **Consider adding a timeout or maximum iteration count for safety**:
   ```python
   max_iterations: int = 1000
   iteration: int = 0
   
   while condition and iteration < max_iterations:
       # Code here
       iteration += 1
   
   if iteration >= max_iterations:
       print("Warning: Maximum iterations reached")
   ```

## CONCLUSION

While loops are a powerful control structure in Python, offering flexibility when the number 
of iterations is not known in advance or when a loop needs to continue until a specific 
condition is met. Unlike for loops, which iterate over a fixed sequence, while loops check 
a condition before each iteration and continue as long as that condition remains True.

Key takeaways:
- While loops continue as long as their condition is True
- They're ideal when the number of iterations is unknown
- Be careful to avoid infinite loops by ensuring the condition can become False
- Use break to exit a loop early and continue to skip the rest of the current iteration
- The else clause executes after a while loop completes normally (not via break)
- Choose between while loops and for loops based on the specific requirements of your task

In the next lessons, we'll continue to build on these fundamental control structures to 
create more complex and useful programs.
"""
