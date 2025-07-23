import random

top = input("Enter the upper limit for the guessing game: ")
if top.isdigit():
    top = int(top)

    if top <= 0:
        print("Please enter a number greater than 0.")
        quit()
else:
    print("Please enter a valid number.")
    quit()

guesses = 0
random_number = random.randint(0, top)
print("Welcome to the Number Guessing Game!")

while True:
    guesses += 1
    guess = input("Make a Guess: ")
    if guess.isdigit():
        guess = int(guess)
    else:
        print("Please enter a valid number.")
        continue

    if guess == random_number:
        print("Congratulations! You've guessed the number!")
        break

    else:
        print("Wrong guess. Try again.")

print(f"You guessed the number {random_number} in {guesses} tries.")
