import random


def roll():
    dice = [1, 2, 3, 4, 5, 6]
    return random.choice(dice)


while True:
    print("Welcome to PIG")
    players = input("Please Enter the Number of Players(2-4) :")
    if players.isdigit():
        players = int(players)
        if 2 <= players <= 4:
            break
        else:
            print("Must have 2-4 players")
    else:
        print("Invalid input!")

names = []
for i in range(players):
    name = input(f"Enter the name of Player {i+1} ").strip()
    if name == " ":
        name = f"Player {i + 1}"
    names.append(name)

scores = [0 for _ in range(players)]
maxi = random.randint(1, 100)
while max(scores) < maxi:
    for idx in range(players):
        print("\n" + "-" * 40)
        print(f"It is {names[idx]}'s turn")
        print(f"Your total score is {scores[idx]}")
        print("\n" + "-" * 40)
        current = 0

        while True:
            ch = input("Would you like to Roll(y/n)")

            if ch.lower() != 'y':
                break

            v = roll()
            if v == 1:
                print("You rolled a 1, your turn is over")
                current = 0
                scores[idx] = 0
                break

            else:
                current += v
                print(f"You have rolled a {v}!\n")
        scores[idx] += current
        print(f"\nYour total score is {scores[idx]}")

maximum = max(scores)
winner = scores.index(maximum)
print("\n" + "-" * 40)
print(
    f"\n\nThe Winner PIG is: {names[winner]} The final score to achieve was {maxi}")
print("\n" + "-" * 40)
