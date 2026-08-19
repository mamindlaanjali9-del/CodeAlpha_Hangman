import random

# List of words
words = [
    "python",
    "computer",
    "programming",
    "developer",
    "keyboard"
]

# Choose a random word
word = random.choice(words)

# Create hidden word
display = ["_"] * len(word)

# Game settings
attempts = 6
guessed_letters = []

print("================================")
print("       HANGMAN GAME")
print("================================")
print("Guess the hidden word!")
print("You have 6 wrong attempts.")

while attempts > 0:

    print("\nWord:", " ".join(display))
    print("Attempts left:", attempts)

    if guessed_letters:
        print("Guessed letters:", " ".join(guessed_letters))
    else:
        print("Guessed letters: None")

    guess = input("Guess a letter: ").lower().strip()

    # Check input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    # Check repeated guess
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Correct guess
    if guess in word:

        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess

        print("Correct guess!")

    # Wrong guess
    else:
        attempts -= 1
        print("Wrong guess!")

    # Check winning condition
    if "_" not in display:
        print("\nWord:", " ".join(display))
        print("Congratulations! You guessed the word!")
        break

# Check losing condition
if attempts == 0:
    print("\nGame Over!")
    print("The word was:", word)

print("\nThank you for playing Hangman!")