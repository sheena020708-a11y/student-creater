import random

WORDS = ["python", "computer", "programming", "developer", "keyboard"]

HANGMAN_ART = [
    """
     +---+
     |   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
    =========
    """
]


def play_hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_attempts = 0
    max_attempts = 6

    print("Welcome to Hangman Word Guessing Game!")

    while wrong_attempts < max_attempts:
        print(HANGMAN_ART[wrong_attempts])

        display_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )
        print("Word:", display_word)
        print("Guessed letters:", ", ".join(sorted(guessed_letters)) or "None")
        print("Attempts remaining:", max_attempts - wrong_attempts)

        if all(letter in guessed_letters for letter in secret_word):
            print("\nCongratulations! You guessed the word!")
            return

        guess = input("\nEnter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter exactly one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. No attempt is deducted.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")
        else:
            wrong_attempts += 1
            print("Wrong guess!")

    print(HANGMAN_ART[max_attempts])
    print("\nGame over! You ran out of attempts.")
    print("The correct word was:", secret_word)


if __name__ == "__main__":
    play_hangman()
