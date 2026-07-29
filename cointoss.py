import random

call = input("Please choose a side: Heads or Tails\n").lower()
random_no = random.randint(0, 1)
result = ""

print(random_no)

if random_no == 0:
    result = "tails"
else:
    result = "heads"

if call == result:
    print(f"You chose {call} and the result was {result} You\'ve won the toss")
else:
    print(
        f"You chose {call} and the result was {result} You\'ve lost the toss")
