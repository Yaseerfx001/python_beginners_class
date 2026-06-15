"""
# Development Environment for Python
# Prepared by Jason & Joseph

"The compiler judges your code before it ever runs, while the interpreter 
waits until execution to reveal your sins. Choose your executioner wisely."
- From 'Digital Penance and Salvation'

## COMPILERS AND INTERPRETERS

When we write code, we're writing instructions in a language that humans can understand.
However, computers only understand machine code (binary instructions - 1s and 0s).
We need a way to translate our human-readable code into machine code.

There are two main approaches to this translation:

1. Compilers:
   - Translate the entire program at once before execution
   - The resulting executable file can run without the original source code
   - Examples: C, C++, Rust
   - Advantages: Faster execution, catches many errors before running
   - Disadvantages: Longer development cycle, platform-specific executables

2. Interpreters:
   - Translate and execute the code line by line
   - The source code must be present each time the program runs
   - Examples: Python, JavaScript, Ruby
   - Advantages: Easier debugging, platform independence, immediate feedback
   - Disadvantages: Generally slower execution

Python uses an interpreter, but with a twist. It first compiles your code to an intermediate
form called "bytecode" and then interprets that bytecode. This approach gives Python some
of the advantages of both compiled and interpreted languages.

## TEXT EDITORS AND IDEs

To write Python code, you need a place to type and save your programs. You have two main options:

1. Text Editors:
   - Simple programs for editing text files
   - Lightweight and fast
   - Examples: Notepad, Sublime Text, VS Code, Vim
   - Best for: Quick edits, small scripts, learning the basics

2. Integrated Development Environments (IDEs):
   - Comprehensive software packages with many built-in tools
   - Features include: code completion, debugging tools, project management
   - Examples: PyCharm, Visual Studio, Spyder
   - Best for: Larger projects, professional development

For this course, we recommend JetBrains PyCharm (we'll install the JetBrains Toolbox later).
PyCharm provides helpful features while you're learning:
   - Code highlighting (different colors for different parts of code)
   - Error detection (red squiggly lines under potential problems)
   - Code completion (suggestions as you type)
   - Integrated terminal (to run your code)

## WHAT IS A PROGRAMMING LANGUAGE?

A programming language is a formal language with a specific set of rules (syntax) that allows
humans to communicate instructions to a computer.

Key components of a programming language:

1. Syntax:
   - The rules that define how to write valid code
   - Similar to grammar in natural languages
   - Example: In Python, indentation matters and defines code blocks

2. Semantics:
   - The meaning behind the code
   - What the computer should actually do when it encounters specific syntax

3. Standard Library:
   - Built-in functions and modules that come with the language
   - Provides common functionality without requiring you to write it yourself

4. Runtime Environment:
   - The system that executes your code
   - Manages memory, handles errors, and interfaces with the operating system

Python as a programming language:

- High-level: Abstracts away many complex details
- General-purpose: Can be used for many different types of applications
- Interpreted: Code is executed line by line
- Dynamically typed: Variable types are determined at runtime
- Strongly typed: Once a variable has a type, certain operations with other types are restricted
- Object-oriented: Based on the concept of "objects" that can contain data and code

In this course, we'll focus on learning Python 3, which is the current and future version of Python.
Python 2 reached its end of life in 2020 and should no longer be used for new projects.
"""
