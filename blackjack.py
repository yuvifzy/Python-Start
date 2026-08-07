import random

print("""
 _     _            _    _            _    
| |   | |          | |  (_)          | |   
| |__ | | __ _  ___| | ___  __ _  ___| | __
| '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
| |_) | | (_| | (__|   <| | (_| | (__|   < 
|_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
                       _/ |                
                      |__/           
""")
win = """
 __   __           __        ___       _ 
 \ \ / /__  _   _  \ \      / (_)_ __ | |
  \ V / _ \| | | |  \ \ /\ / /| | '_ \| |
   | | (_) | |_| |   \ V  V / | | | | |_|
   |_|\___/ \__,_|    \_/\_/  |_|_| |_(_)
"""

lose = """
 __   __            _                   _ 
 \ \ / /__  _   _  | |    ___  ___  ___| |
  \ V / _ \| | | | | |   / _ \/ __|/ _ \ |
   | | (_) | |_| | | |__| (_) \__ \  __/_|
   |_|\___/ \__,_| |_____\___/|___/\___(_)
"""

tie = """
  ____  ____      ___        ___ _ 
 |  _ \|  _ \    / \ \      / / | |
 | | | | |_) |  / _ \ \ /\ / /| | |
 | |_| |  _ <  / ___ \ V  V / |_|_|
 |____/|_| \_\/_/   \_\_/\_/  (_|_)
"""


cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

while True:
    player = []
    dealer = []
    choice = input(
        "Do you want to Play the game of BlackJack? [y/n]: ").lower()

    print("\n" + "-"*40)
    print("\n\tThe round begins!\n")
    print("\n" + "-"*40)

    player.append(random.choice(cards))
    player.append(random.choice(cards))
    p_total = sum(player)
    dealer.append(random.choice(cards))
    dealer.append(random.choice(cards))
    d_total = sum(dealer)

    print(f"Your current hand is: {player} with a Total: {p_total}")
    print(f"The Dealer's First card is {dealer[0]}")

    while True:
        draw = input("Hit? (y/n): ").lower()

        if draw == "y":
            player.append(random.choice(cards))
            p_total = sum(player)
            if p_total > 21:
                break
        else:
            break

    if p_total > 21:
        print("\n" + "-"*40)
        print(f"\n\nYour total {p_total} went over 21. You Lose")
        print("\n" + "-"*40)
        print(lose)
        break
    if d_total > 21:
        print("\n" + "-"*40)
        print(f"\n\nThe Dealer's total {d_total} went over 21. You Win")
        print("\n" + "-"*40)
        print(win)
        break

    while d_total < 17:
        dealer.append(random.choice(cards))
        d_total = sum(dealer)

    print(
        f"\n\nThe Player's Final hand is {player} with a Total of: {p_total}")
    print(f"The Dealer's Final hand is {dealer} with a Total of: {d_total}")

    print("\n" + "-"*40)
    if p_total > d_total:
        print("\n\tThe Player Wins!")
        print(win)
    elif p_total < d_total:
        print("\n\tThe Dealer Wins!")
        print(lose)
    else:
        print("\n\tThe Game is Tied!")
        print(tie)
    print("\n" + "-"*40)

    if choice == "n":
        break
