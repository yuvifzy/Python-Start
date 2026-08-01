import random

# try to import art and word list; fall back to local defaults if unavailable
from hangman_art import graphic

from hangmanwords import words


selected = random.choice(words)

guessed = set()
game_over = False
lives = 6

print("Welcome to Hangman!")

while not game_over:
    guess = input("Guess a letter: ").lower().strip()
    if not guess or len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed:
        print(f"You already guessed '{guess}'.")
    else:
        guessed.add(guess)
        if guess in selected:
            print("Correct!")
        else:
            lives -= 1
            print("Wrong!")
            print(
                f"You Guessed {guess}, That is incorrect. You Lose a Life! {6 - lives}")

    display = "".join([c if c in guessed else "_" for c in selected])

    wrong_guesses = 6 - lives
    if wrong_guesses < 0:
        wrong_guesses = 0
    if wrong_guesses > len(graphic) - 1:
        wrong_guesses = len(graphic) - 1

    print(graphic[wrong_guesses])
    print(display)
    print(f"Guessed letters: {', '.join(sorted(guessed))}")

    if "_" not in display:
        print(f"Congratulations — you guessed the word: {selected}!")
        game_over = True
    elif lives <= 0:
        print(f"You lost — the word was: {selected}")
        game_over = True
