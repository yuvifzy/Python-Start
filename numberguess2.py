import random


def compare(guess, game):
    if guess < game:
        print("Too Low")
        return False
    elif guess > game:
        print("Too High")
        return False
    else:
        print("Your Guess was Correct")
        return True


def difficulty(level):
    if level == "easy":
        print("You have 10 attempts to guess the Number")
        return 10
    elif level == "hard":
        print("You have 5 attempts to guess the Number")
        return 5
    else:
        print("Please choose a valid option")


print("Welcome to Number Guessing Game!")
print("The Game thinks of a number between 1-100")

game = random.randint(1, 100)

diff = input("Choose a Difficulty: [EASY/HARD] ").lower()
c = True

while c == True:
    guesses = difficulty(diff)
    for i in range(1, guesses+1):
        guess = int(input("Make a guess: "))

        if compare(guess, game) == False:
            guesses -= 1
            print(f"You have {guesses} attempts to Guess Again")
            if guesses == 0:
                print("You Lose")
                c = False
                break
        else:
            print(f"You Win! The nummber was {game}")
            c = False
            break
