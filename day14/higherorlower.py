from data import data
import random
import os


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


logo = """
         _       _     _          _              _       _    _            _       
        / /\    / /\  /\ \       /\ \           / /\    / /\ /\ \         /\ \     
       / / /   / / /  \ \ \     /  \ \         / / /   / / //  \ \       /  \ \    
      / /_/   / / /   /\ \_\   / /\ \_\       / /_/   / / // /\ \ \     / /\ \ \   
     / /\ \__/ / /   / /\/_/  / / /\/_/      / /\ \__/ / // / /\ \_\   / / /\ \_\  
    / /\ \___\/ /   / / /    / / / ______   / /\ \___\/ // /_/_ \/_/  / / /_/ / /  
   / / /\/___/ /   / / /    / / / /\_____\ / / /\/___/ // /____/\    / / /__\/ /   
  / / /   / / /   / / /    / / /  \/____ // / /   / / // /\____\/   / / /_____/    
 / / /   / / /___/ / /__  / / /_____/ / // / /   / / // / /______  / / /\ \ \      
/ / /   / / //\__\/_/___\/ / /______\/ // / /   / / // / /_______\/ / /  \ \ \     
\/_/    \/_/ \/_________/\/___________/ \/_/    \/_/ \/__________/\/_/    \_\/     
         _             _            _             _            _                   
        _\ \          /\ \         / /\      _   /\ \         /\ \                 
       /\__ \        /  \ \       / / /    / /\ /  \ \       /  \ \                
      / /_ \_\      / /\ \ \     / / /    / / // /\ \ \     / /\ \ \               
     / / /\/_/     / / /\ \ \   / / /_   / / // / /\ \_\   / / /\ \_\              
    / / /         / / /  \ \_\ / /_//_/\/ / // /_/_ \/_/  / / /_/ / /              
   / / /         / / /   / / // _______/\/ // /____/\    / / /__\/ /               
  / / / ____    / / /   / / // /  \____\  // /\____\/   / / /_____/                
 / /_/_/ ___/\ / / /___/ / //_/ /\ \ /\ \// / /______  / / /\ \ \                  
/_______/\__\// / /____\/ / \_\//_/ /_/ // / /_______\/ / /  \ \ \                 
\_______\/    \/_________/      \_\/\_\/ \/__________/\/_/    \_\/                                                                              
"""
vs = """
____    ____   _______.
\   \  /   /  /       |
 \   \/   /  |   (----`
  \      /    \   \    
   \    / .----)   |   
    \__/  |_______/    
                       
"""
womp = """
____    __    ____  ______   .___  ___. .______      ____    __    ____  ______   .___  ___. .______   
\   \  /  \  /   / /  __  \  |   \/   | |   _  \     \   \  /  \  /   / /  __  \  |   \/   | |   _  \  
 \   \/    \/   / |  |  |  | |  \  /  | |  |_)  |     \   \/    \/   / |  |  |  | |  \  /  | |  |_)  | 
  \            /  |  |  |  | |  |\/|  | |   ___/       \            /  |  |  |  | |  |\/|  | |   ___/  
   \    /\    /   |  `--'  | |  |  |  | |  |            \    /\    /   |  `--'  | |  |  |  | |  |      
    \__/  \__/     \______/  |__|  |__| | _|             \__/  \__/     \______/  |__|  |__| | _|   
"""


def account_choose():
    account = random.choice(data)
    name = account["name"]
    fol = account["follower_count"]
    occ = account["occupation"]
    L = [account, name, fol, occ]
    return L


def compare(a, b):
    if a[2] > b[2]:
        return "A"
    elif a[2] < b[2]:
        return "B"


print(logo)

B = account_choose()
score = 0
c = True
while c:
    print("\n\n\n")
    A = B
    print(f"Compare A: {A[1]}, a {A[3]}")
    print(vs)
    B = account_choose()
    while A == B:
        B = account_choose()
    print(f"Against B: {B[1]}, a {B[3]}")

    answer = compare(A, B)
    choice = input(
        "Who has the Highest Followers? Choose between A and B:\t").upper()
    if choice in ["A", "B"]:

        if choice == answer:
            score += 1
            clear()
            print(logo)
            print(f"You have Guessed Correct! Your current score is: {score}")

        else:
            clear()
            print(womp)
            print("You've Guessed wrong!")
            print(f"Your final score is: {score}")
            c = False
            break
    else:
        print("Please enter a valid option next time.")
        clear()
        print(logo)
