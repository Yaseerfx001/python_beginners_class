"""
# Command Shell Basics
# Prepared by Jason & Joseph

"The command line is a dark void where characters vanish with each keystroke. 
One misplaced command, one wrong flag, and your precious files dissolve into the digital abyss."
- Terminal Memoirs

## INTRODUCTION TO THE COMMAND SHELL

The command shell (also called terminal, command prompt, or console) is a text-based interface
for interacting with your computer. Instead of clicking icons and buttons, you type commands
that tell the computer what to do.

Why learn the command shell?
- It's often faster than using a graphical interface
- Some programming tools are only available through the command line
- It helps you understand how your computer works
- It's an essential skill for any programmer

## ACCESSING THE COMMAND SHELL

On different operating systems, you can access the command shell in different ways:

Windows:
- Press Win+R, type "cmd" and press Enter
- Or search for "Command Prompt" in the Start menu

macOS:
- Open "Terminal" from Applications > Utilities
- Or use Spotlight (Cmd+Space) and search for "Terminal"

Linux:
- Usually Ctrl+Alt+T opens a terminal
- Or look for "Terminal" in your applications menu

## BASIC COMMANDS

Here are the most essential commands you'll need to navigate and work with files:

### CHANGE DIRECTORY (cd)

The 'cd' command lets you move between folders (directories) on your computer.

```
cd folder_name     # Move into a folder
cd ..              # Move up one level (to the parent folder)
cd ~               # Move to your home directory
cd /               # Move to the root directory (top level)
cd C:\\Users\\Name  # Windows: Move to a specific path
cd /Users/Name     # Mac/Linux: Move to a specific path
```

Examples:
```
cd Documents
cd ..
cd C:\\Users\\Jason\\Python
```

### DIRECTORY LISTING (dir / ls)

These commands show you what files and folders are in your current location.

Windows:
```
dir                # List files and folders
```

macOS/Linux:
```
ls                 # List files and folders
ls -l              # List with detailed information
ls -a              # List including hidden files
```

### RUNNING PYTHON

To start the Python interpreter:

```
python             # Start Python (may be 'python3' on some systems)
```

Once in Python, you'll see a prompt that looks like `>>>`. This is where you can type Python code.
To exit Python and return to the command shell:

```
exit()             # Or press Ctrl+Z followed by Enter on Windows
```

### GETTING HELP

If you're unsure about a command:

```
help               # General help (Windows)
help command_name  # Help for a specific command (Windows)
man command_name   # Help for a specific command (macOS/Linux)
```

### CLEARING THE SCREEN

When your terminal gets cluttered:

Windows:
```
cls                # Clear the screen
```

macOS/Linux:
```
clear              # Clear the screen
```

## TIPS FOR USING THE COMMAND SHELL

1. The TAB key can autocomplete file and folder names - this saves typing and helps avoid mistakes.

2. The up and down arrow keys let you cycle through previously used commands.

3. Commands are case-sensitive on macOS and Linux, but not on Windows.

4. If you're not sure what a command does, always look it up before running it.

5. Be careful with commands that delete or modify files - there's often no "undo" button!
   One mistyped character in 'rm -rf' and you'll be adding "computer recovery technician" 
   to your resume faster than you can say "backup."

## PRACTICE EXERCISE

Open your command shell and try these tasks:

1. Navigate to your Documents folder using `cd`
2. List the contents using `dir` or `ls`
3. Create a new folder called "PythonClass" using `mkdir PythonClass`
4. Navigate into that folder
5. Start Python and try typing `print("Hello from the command line!")`
6. Exit Python and clear your screen

Remember: The command shell is a powerful tool, and like any tool, it takes practice to use effectively.
Don't worry if it feels strange at first - it will become more natural with time.
"""
