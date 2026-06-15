"""
# The Random Module in Python
# Prepared by Jason & Joseph

"Random numbers are the dice rolls of the digital gods, 
deterministic yet unpredictable to mortal eyes. With each call to randint(), 
we blindly accept the judgment of an algorithm that appears to embrace chaos
while secretly following strict mathematical law."
- From 'The Digital Oracle: On Computational Divination'

## INTRODUCTION TO THE RANDOM MODULE

The `random` module in Python provides functions for generating random numbers and making
random selections. This module is essential for a wide range of applications, including:

- Games and simulations
- Statistical sampling
- Cryptography (though for security-critical applications, use the `secrets` module)
- Testing with randomized data
- Randomized algorithms

To use the random module, you first need to import it:

```python
import random
```

Let's explore the key functions provided by this module.

## GENERATING RANDOM INTEGERS: randint()

The `randint(a, b)` function returns a random integer between `a` and `b`, inclusive:

```python
# Generate a random integer between 1 and 10 (inclusive)
random_number: int = random.randint(1, 10)
print(random_number)  # Could be any integer from 1 to 10

# Roll a six-sided die
dice_roll: int = random.randint(1, 6)
print(f"You rolled a {dice_roll}")

# Generate a random year between 2000 and 2025
year: int = random.randint(2000, 2025)
print(f"Random year: {year}")
```

This function is useful when you need a random integer within a specific range, such as
simulating dice rolls, generating random ages, or selecting random indices.

## SELECTING A RANDOM ITEM: choice()

The `choice(sequence)` function returns a randomly selected element from a non-empty sequence:

```python
# Select a random color from a list
colors: list = ["red", "green", "blue", "yellow", "purple"]
random_color: str = random.choice(colors)
print(f"Random color: {random_color}")

# Select a random character from a string
alphabet: str = "abcdefghijklmnopqrstuvwxyz"
random_letter: str = random.choice(alphabet)
print(f"Random letter: {random_letter}")

# Select a random card suit
suits: tuple = ("Hearts", "Diamonds", "Clubs", "Spades")
random_suit: str = random.choice(suits)
print(f"Random suit: {random_suit}")
```

The `choice()` function is great for selecting a single random item from a collection.

## SELECTING MULTIPLE RANDOM ITEMS: choices()

The `choices(population, weights=None, k=1)` function returns a list of `k` elements chosen
from the population with replacement (which means the same item can be selected multiple times):

```python
# Select 3 random colors (with replacement)
colors: list = ["red", "green", "blue", "yellow", "purple"]
random_colors: list = random.choices(colors, k=3)
print(f"Random colors: {random_colors}")  # Could contain duplicates

# Weighted selection (some items are more likely to be chosen)
options: list = ["win", "lose", "draw"]
weights: list = [0.2, 0.5, 0.3]  # 20% win, 50% lose, 30% draw
result: list = random.choices(options, weights=weights, k=1)
print(f"Game result: {result[0]}")

# Simulate rolling 5 dice
dice_rolls: list = random.choices(range(1, 7), k=5)
print(f"Dice rolls: {dice_rolls}")
```

The `weights` parameter allows you to assign different probabilities to each item in the
population, making some items more likely to be selected than others.

## SAMPLING WITHOUT REPLACEMENT: sample()

The `sample(population, k)` function returns a list of `k` unique elements chosen from the
population without replacement (meaning each item can be selected at most once):

```python
# Select 3 unique colors (without replacement)
colors: list = ["red", "green", "blue", "yellow", "purple"]
sampled_colors: list = random.sample(colors, k=3)
print(f"Sampled colors: {sampled_colors}")  # No duplicates

# Draw 5 cards from a deck
suits: list = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks: list = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

# Create a deck of cards
deck: list = [f"{rank} of {suit}" for suit in suits for rank in ranks]
hand: list = random.sample(deck, k=5)
print("Your hand:")
for card in hand:
    print(f"- {card}")

# Select random winners from a list of participants
participants: list = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"]
winners: list = random.sample(participants, k=3)
print(f"Winners: {winners}")
```

Unlike `choices()`, the `sample()` function guarantees that each item will be selected at most
once. This is useful for simulations where sampling the same item multiple times doesn't make
sense, like drawing cards from a deck or selecting winners from a pool of participants.

## GENERATING RANDOM FLOATING-POINT NUMBERS: uniform()

The `uniform(a, b)` function returns a random floating-point number between `a` and `b`:

```python
# Generate a random float between 0 and 1
random_float: float = random.uniform(0, 1)
print(f"Random float (0-1): {random_float}")

# Generate a random temperature between -10 and 40 degrees
temperature: float = random.uniform(-10, 40)
print(f"Random temperature: {temperature:.1f}°C")

# Generate a random price between 10 and 100 dollars
price: float = random.uniform(10, 100)
print(f"Random price: ${price:.2f}")
```

This function is useful when you need a random floating-point number within a specific range,
such as generating random measurements, prices, or probabilities.

## SETTING A RANDOM SEED: seed()

The `seed(a=None)` function initializes the random number generator. If you set a specific seed,
the random module will produce the same sequence of random numbers each time you run your program:

```python
# Set a specific seed for reproducibility
random.seed(42)

# These will be the same every time if the seed is the same
print(random.randint(1, 10))
print(random.choice(["red", "green", "blue"]))
print(random.uniform(0, 1))

# If you want different results each time, you can:
# 1. Not call seed() at all (Python uses system time by default)
# 2. Use a different seed each time (e.g., based on current time)
import time
random.seed(int(time.time()))
```

Setting a seed is crucial for:
- Reproducible results in scientific simulations
- Testing random algorithms
- Debugging code that uses randomness

If you don't set a seed, Python uses the system time by default, which gives different results
each time your program runs.

## PRACTICAL EXAMPLES

Let's apply the random module to some practical examples:

### Example 1: Simple Number Guessing Game

```python
import random

def number_guessing_game() -> None:
    """A simple number guessing game."""
    # Generate a random number between 1 and 100
    secret_number: int = random.randint(1, 100)
    attempts: int = 0
    max_attempts: int = 10
    
    print("Welcome to the Number Guessing Game!")
    print(f"I'm thinking of a number between 1 and 100. You have {max_attempts} attempts.")
    
    while attempts < max_attempts:
        # Get user's guess
        try:
            guess_str: str = input("Enter your guess: ")
            guess: int = int(guess_str)
            
            # Increment attempts
            attempts += 1
            
            # Check the guess
            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"Congratulations! You guessed the number in {attempts} attempts!")
                return
            
            # Inform the user of remaining attempts
            remaining: int = max_attempts - attempts
            if remaining > 0:
                print(f"You have {remaining} attempts remaining.")
            
        except ValueError:
            print("Please enter a valid number.")
    
    print(f"Game over! The number was {secret_number}.")

# Run the game
if __name__ == "__main__":
    number_guessing_game()
```

### Example 2: Random Password Generator

```python
import random

def generate_password(length: int = 12, include_uppercase: bool = True, 
                      include_digits: bool = True, include_symbols: bool = True) -> str:
    """Generate a random password of specified length."""
    # Define character sets
    lowercase: str = "abcdefghijklmnopqrstuvwxyz"
    uppercase: str = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    digits: str = "0123456789"
    symbols: str = "!@#$%^&*()-_=+[]{}|;:,.<>?"
    
    # Start with lowercase letters
    characters: str = lowercase
    
    # Add other character sets based on parameters
    if include_uppercase:
        characters += uppercase
    if include_digits:
        characters += digits
    if include_symbols:
        characters += symbols
    
    # Ensure the password has at least one character from each required set
    password: list = []
    
    # Add one lowercase letter
    password.append(random.choice(lowercase))
    
    # Add one uppercase letter if required
    if include_uppercase:
        password.append(random.choice(uppercase))
    
    # Add one digit if required
    if include_digits:
        password.append(random.choice(digits))
    
    # Add one symbol if required
    if include_symbols:
        password.append(random.choice(symbols))
    
    # Fill the rest of the password with random characters
    remaining_length: int = length - len(password)
    password.extend(random.choices(characters, k=remaining_length))
    
    # Shuffle the password characters to make it more random
    random.shuffle(password)
    
    # Convert the list of characters to a string
    return "".join(password)

# Generate and display passwords
print("Generated Passwords:")
print(f"Default (12 chars, all types): {generate_password()}")
print(f"8 chars, no symbols: {generate_password(8, include_symbols=False)}")
print(f"16 chars, letters only: {generate_password(16, include_digits=False, include_symbols=False)}")
print(f"10 chars, lowercase and digits only: {generate_password(10, include_uppercase=False, include_symbols=False)}")
```

### Example 3: Card Shuffling and Dealing

```python
import random

def create_deck() -> list:
    """Create a standard deck of 52 playing cards."""
    suits: list = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks: list = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
    
    # Create a deck of cards
    deck: list = [f"{rank} of {suit}" for suit in suits for rank in ranks]
    return deck

def shuffle_deck(deck: list) -> None:
    """Shuffle the deck in-place."""
    random.shuffle(deck)

def deal_cards(deck: list, num_players: int, cards_per_player: int) -> list:
    """Deal cards to players from the deck."""
    if num_players * cards_per_player > len(deck):
        raise ValueError("Not enough cards in the deck")
    
    # Create empty hands for each player
    hands: list = [[] for _ in range(num_players)]
    
    # Deal cards one at a time to each player
    for i in range(cards_per_player):
        for player in range(num_players):
            # Take the top card from the deck and add it to the player's hand
            hands[player].append(deck.pop(0))
    
    return hands

# Example usage
def play_card_game() -> None:
    """Simulate a simple card game."""
    # Create and shuffle a deck
    deck: list = create_deck()
    shuffle_deck(deck)
    
    # Get game parameters
    num_players: int = 4
    cards_per_player: int = 5
    
    # Deal cards to players
    player_hands: list = deal_cards(deck, num_players, cards_per_player)
    
    # Display each player's hand
    for i, hand in enumerate(player_hands):
        print(f"Player {i+1}'s hand:")
        for card in hand:
            print(f"- {card}")
        print()
    
    # Display remaining cards in the deck
    print(f"Remaining cards in the deck: {len(deck)}")

# Run the card game simulation
play_card_game()
```

## BEST PRACTICES AND TIPS

1. **Use the right function for your needs**:
   - `randint()` for random integers in a range
   - `choice()` for selecting a single random item
   - `choices()` for selecting multiple items with replacement
   - `sample()` for selecting unique items without replacement
   - `uniform()` for random floating-point numbers

2. **Set a seed for reproducibility when needed**:
   ```python
   # Set a seed for reproducible results (e.g., in tests)
   random.seed(42)
   ```

3. **For security-sensitive applications, use the `secrets` module**:
   ```python
   # For cryptographically secure random numbers
   import secrets
   secure_token: str = secrets.token_hex(16)  # 32 character hex string
   ```

4. **Consider performance for large-scale applications**:
   - The `random` module is generally fast, but for very large simulations, more specialized libraries like NumPy might be more efficient.

5. **Use weighted probabilities with `choices()`**:
   ```python
   # Simulate a biased coin (60% heads, 40% tails)
   outcomes: list = ["heads", "tails"]
   weights: list = [0.6, 0.4]
   result: str = random.choices(outcomes, weights=weights, k=1)[0]
   ```

6. **Shuffle in-place with `shuffle()`** (not covered in detail above):
   ```python
   my_list: list = [1, 2, 3, 4, 5]
   random.shuffle(my_list)  # Shuffles the list in-place
   print(my_list)  # [3, 1, 5, 2, 4] (order will vary)
   ```

## PROJECT PREVIEW: ROCK-PAPER-SCISSORS

In the assignment section, you'll be building a Rock-Paper-Scissors game. Here's a preview
of how the random module will be used in that project:

```python
import random

def get_computer_choice() -> str:
    """Generate a random choice for the computer."""
    choices: list = ["rock", "paper", "scissors"]
    return random.choice(choices)

def determine_winner(player_choice: str, computer_choice: str) -> str:
    """Determine the winner of the game."""
    if player_choice == computer_choice:
        return "It's a tie!"
    
    if (
        (player_choice == "rock" and computer_choice == "scissors") or
        (player_choice == "paper" and computer_choice == "rock") or
        (player_choice == "scissors" and computer_choice == "paper")
    ):
        return "You win!"
    else:
        return "Computer wins!"

def play_round() -> None:
    """Play one round of Rock-Paper-Scissors."""
    # Get player's choice
    player_choice: str = input("Enter your choice (rock/paper/scissors): ").lower()
    
    # Validate player's choice
    valid_choices: list = ["rock", "paper", "scissors"]
    if player_choice not in valid_choices:
        print("Invalid choice. Please enter rock, paper, or scissors.")
        return
    
    # Get computer's choice
    computer_choice: str = get_computer_choice()
    print(f"Computer chose: {computer_choice}")
    
    # Determine and display the winner
    result: str = determine_winner(player_choice, computer_choice)
    print(result)

# Play a round of Rock-Paper-Scissors
play_round()
```

In the full project, you'll expand on this to keep track of scores, play multiple rounds,
and add more features to create a complete game.

## CONCLUSION

The random module is a powerful tool for generating random numbers and making random selections
in Python. It provides a variety of functions for different types of randomization, from simple
integer generation to weighted sampling.

Understanding how to use the random module effectively is essential for creating games,
simulations, and other applications that require randomness. By combining these functions with
other Python features, you can create complex and interesting programs that behave differently
each time they run.

Key takeaways:
- `randint(a, b)` generates random integers between a and b (inclusive)
- `choice(sequence)` selects a random item from a sequence
- `choices(population, weights, k)` selects k items with replacement, optionally with weighted probabilities
- `sample(population, k)` selects k unique items without replacement
- `uniform(a, b)` generates random floating-point numbers between a and b
- `seed(a)` initializes the random number generator for reproducible results

In the next lessons, we'll explore loops in more detail, which pair well with the random module
for creating games and simulations.
"""
