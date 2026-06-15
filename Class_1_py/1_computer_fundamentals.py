"""
# Computer Fundamentals
# Prepared by Jason & Joseph

"As the wise man counts all material goods as nothing, so the student
of wisdom should esteem all sensible objects as worthless in comparison
with the knowledge of the truth." - St. Thomas Aquinas

## TRANSISTORS AND THE BIT

In the world of computing, everything starts with something incredibly small: the transistor.
A transistor is a tiny electronic component that acts like a switch. It can be either ON or OFF.

This ON/OFF state is the foundation of all computing:
- ON state is represented as 1
- OFF state is represented as 0

This single unit of information (1 or 0) is called a 'bit', which stands for 'binary digit'.

Think of a light switch:
- When the switch is up, the light is ON (1)
- When the switch is down, the light is OFF (0)

Modern computers contain billions of these tiny switches (transistors), all working together
to process information.

## BITS, BYTES, AND MEMORY

Since a single bit can only hold a value of 0 or 1, we need to group bits together to represent
more complex information:

1 byte = 8 bits

With 8 bits grouped together, we can represent 256 different values (2^8 = 256).
This is why a single byte can store a number from 0-255, or a single character like 'A'.

Memory units build from here:
- 1 Kilobyte (KB) = 1,024 bytes
- 1 Megabyte (MB) = 1,024 KB
- 1 Gigabyte (GB) = 1,024 MB
- 1 Terabyte (TB) = 1,024 GB

Your computer's ability to run programs depends on these memory units. When you see a computer
with "8GB of RAM" or a "1TB hard drive", these refer to different types of memory storage.

## RAM, STACK, AND HEAP

Memory in a computer is organized in different ways:

RAM (Random Access Memory):
- This is your computer's "working memory"
- It's fast but temporary (volatile) - when your computer turns off, this memory is cleared
- When you run a program, it loads from storage into RAM

Within RAM, memory is organized into two main regions:

1. Stack:
   - A special region of memory that stores information in a "last in, first out" manner
   - It's like a stack of plates - you can only take from the top
   - Used for storing local variables and function call information
   - Memory allocation is fast and happens automatically
   - Has a fixed size, which means it can overflow if too many function calls happen

2. Heap:
   - A larger, more flexible region of memory
   - Used for data whose size might change during program execution
   - Memory must be explicitly allocated and freed
   - Slower than stack memory but more flexible
   - Can grow as needed, up to the limits of available RAM

Understanding these concepts will help you grasp how Python manages memory behind the scenes,
even though Python handles many of these details for you automatically.
"""
