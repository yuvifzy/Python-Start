# Choose your own Adventure
import random
user = input("Enter your Hunter name:  ")
print("\n\t" + "-" * 40)
print("\n\t\t\tGAME START")
print("\n\t" + "-" * 40)

print("\nWelcome to the Great Venture, Master", user)
print("\n You are on a Piece of Stone Seperated from the Land, Levitating 1000ft in the Sky \n")

level = 0


def reward():
    Mitem = ["Wrath Blade", "Iron Hold",
             "Healers Tonic", "Light Speed", "Wizard Wand"]
    return random.choice(Mitem)

item= reward()
inventory = []


def phase1():
    global level
    print("\n\t" + "-" * 40)
    print("\n\tWelcome to Phase 1: The Chance of an Ambition")
    print("\n\t" + "-" * 40)
    answer = int(input("\nInfront of you lie two options: \n"
                       "1. Jump\n"
                       "2. Grow Wings\n"
                       "Enter 1 or 2: "))

    if answer == 1:
        a2 = int(input("\nAs you jumped from so high up, Chances of surviving are slim, you must choose between:\n"
                       "1. Looking for tall high trees and try to break your fall\n"
                       "2. Closing your eyes and praying to the Divine Being "))
        if a2 == 1:
            a3 = input(
                "\nGood Choice! Now to Land safely, What is the talest tree in the world:\n").lower()

            if a3 == "hyperion":  # survived

                print(
                    "\n \nCongratulations! you have answered correct, as a reward you recieve:", reward())
                level += 10
                print("You have reached level", level)
                phase2()
            else:
                print(
                    "\nYou have Answered incorrect and Fallen to your Death! Restart your Game\n")
                return

        elif a2 == 2:
            print("\n\nPraying to The Divine Being\n"
                  "You Entered the Domain of Divinity\n"
                  "The Divine Being Instructs you to find faith in yourself and Look for all Support of all life\n")

            a3 = input("What is the Support of all Life:").lower()

            if a3 == "water":  # survived
                print("\n\nCongratulations! you have answered correct, you successfully found a river and Fell into it,\n"
                      "You have survived and from the river you recieve:", item)
                level += 5
                print("\nYou have reached level", level)
                phase2()
            else:
                print(
                    "You have Answered incorrect and Fallen to your Death! Restart your Game")
                return

        else:
            print("Invalid Answer! Please choose a valid one next time")

    elif answer == 2:
        a2 = (input("You have chosen to Grow Wings, The path of Ambition. The descendant of ____ \n"
                    "Who flew too close to the Sun?")).lower()

        if a2 == "icarus":
            # survived
            print("Icarus, A man who flew too close to the sun has descended to you and gifted you with Wings of Phoenix")
            level += 20
            print("\n\nCongratulations! you have answered correct, you successfully found a river and Fell into it,\n"
                  "You have survived and from the river you recieve:",item)
            print("You have reached level", level)
            phase2()

        else:
            print(
                "You have Answered incorrect and you must now repent the pain of starvation")
            return

    else:
        print("Due to Selecting an Invalid Option you were brutally pierced by 25 swords")
        return


def phase2():
    global level, inventory
    print("\n\nCongratulations on making it to Land\n"
          "Your Level now is:", level)
    
    if inventory:
        print("\nInventory:", ", ".join(inventory))
    else:
        print("\nInventory: Empty")
    print("\n" + "-" * 40)
    print(
        "\n\nWelcome to Phase 2: A Healer's Fate\n")
    print("\n" + "-" * 40)
    print("As you have Jumped from such great height, you must heal yourself")

    hchoice = int(
        input("\nYou can either choose to" \
        "\n1. Use your Healers tonic if you have it" \
        "\n2. Go to the nearest hospital"))
    if hchoice == 1 and "Healers Tonic" in inventory:
        inventory.remove("Healers Tonic")
        print("You have exhausted your Healers Tonic")  # survived
        level += 5
        print("You have reached level", level)
        phase3()

    elif hchoice == 1 and "Healers Tonic" not in inventory:
        print(
            "You do not have Healers Tonic, You recieve A Liar's Death. Restart the Game")
        return

    else:
        a2 = input("You tried to walk to the Hospital and passed out infront of the gate\n"
                   "For the Doctor Mage to find you, What is the organ that pumps blood?").lower()  # survived
        if a2 == "heart":
            print("The Doctors found and saved you.")
            level += 10
            print("You have reached level", level)
            phase3()
        else:
            print(
                "You have Answered incorrect and Fallen to your Death! Restart your Game")
            return


def phase3():
    global level
    print("\n\nCongratulations on Surviving The Hospital\n"
          "Your Level now is:", level)
    print(
        "\n\nWelcome to Phase 3: The Hunter's Beginning [UNDER CONSTRUCTION]")
    
    return


phase1()
