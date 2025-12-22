import random

rock = ''' ROCK
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = ''' PAPER
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = ''' SCISSOR
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
u_wins = 0
c_wins = 0
t = 0

names = ["rock", "paper", "scissors"]
options = [rock, paper, scissors]

while True:
    random_num = random.randint(0, 2)
    uinput = input(
        "Choose your option(1.rock, 2.paper, 3.scissors) or q to Quit \n")

    c_input = names[random_num]
    cinput = options[random_num]

    if uinput == "q":
        break

    if int(uinput) < 1 or int(uinput) > 3:
        print("Invalid choice")
        continue

    else:
        user_choice = options[int(uinput) - 1]
        print(f"you chose {user_choice} \nand computer chose \n{cinput}")
        if uinput == "1" and c_input == "scissors":
            print("You won")
            u_wins += 1

        elif uinput == "2" and c_input == "rock":
            print("You won")
            u_wins += 1

        elif uinput == "3" and c_input == "paper":
            print("You won")
            u_wins += 1

        elif int(uinput) - 1 == random_num:
            print("Its a Tie!")
            t += 1

        else:
            print("You Lost")
            c_wins += 1

print("Thank you for Playing!")
print(f"You won {u_wins} times")
print(f"Computer won {c_wins} times")
print(f"There were {t} ties!")
