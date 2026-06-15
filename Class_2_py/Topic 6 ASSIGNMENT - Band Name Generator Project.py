"""
================================================================================
||                                                                            ||
||    NATIONAL ARTIFICIAL INTELLIGENCE DEVELOPMENT TRAINING (NAIDT)           ||
||    Python for Beginners Course                                             ||
||    MODULE 1, SECTION 6: ASSIGNMENT - Band Name Generator Project           ||
||                                                                            ||
================================================================================

PROJECT GOAL:
To create a program that generates a potential band name by combining the
name of the city a user grew up in with the name of their pet.

CONCEPTS USED:
- print(): To display messages to the user.
- input(): To get information from the user.
- Variables: To store the user's input.
- String Concatenation: To combine the two pieces of text.
- f-Strings: To format the output nicely.
- Type Annotations: To make our code clear and professional.

This project will test your understanding of the basic building blocks we have
covered so far. Let's build it step-by-step.

--------------------------------------------------------------------------------
-- THE LOGIC - STEP-BY-STEP
--------------------------------------------------------------------------------

We need our program to do the following things in order:

1.  Create a greeting for your program.
2.  Ask the user for the city that they grew up in.
3.  Ask the user for the name of a pet.
4.  Combine the name of their city and pet and show them their band name.
5.  Make sure the input cursor shows on a new line.

Let's translate this logic into Python code.

"""

# ------------------------------------------------------------------------------
# -- FINAL CODE - band_name_generator.py
# ------------------------------------------------------------------------------
# You can run this entire file to see the project in action.

# Step 1: Create a greeting for your program.
# We will use the print() function to display a welcome message.
print("Welcome to the NCAIR Band Name Generator!")
print("Answer a couple of questions to get your cool new band name.")
print("---------------------------------------------------------")


# Step 2: Ask the user for the city that they grew up in.
# We use the input() function to ask the question and store the answer
# in a variable called 'city'.
# The '\n' at the end of the question string tells the program to move the
# cursor to a new line before the user starts typing.
city: str = input("What's the name of the city you grew up in?\n")


# Step 3: Ask the user for the name of a pet.
# Similarly, we use input() to get the pet's name and store it in a
# variable called 'pet_name'.
pet_name: str = input("What's your pet's name?\n")


# Step 4: Combine the name of their city and pet.
# We will use an f-string to easily combine the two string variables.
# An f-string allows us to embed expressions inside string literals.
band_name: str = f"{city} {pet_name}"


# Step 5: Show them their band name.
# Finally, we print the result to the user.
print("---------------------------------------------------------")
print(f"Your band name could be: {band_name}")


"""
--------------------------------------------------------------------------------
-- ASSIGNMENT SUBMISSION
--------------------------------------------------------------------------------

1.  Create a new file in PyCharm called `band_name_generator.py`.
2.  Write the code above to create your own version of the program.
3.  Run your program and test it out with different city and pet names.
4.  Ensure your code is clean, commented, and uses type annotations.
5.  Congratulations on building your first Python program!

"""
