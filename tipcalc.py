print("Welcome to the Tip calculator")

amt = int(input("Enter the Total Amount: $"))
tip = int(input("How much do you want to tip 10%, 15%, 18%: "))

total = amt + (amt * (tip/100))
print(f"The total bill amount is ${total}")
people = int(input("Enter the number of people: "))
pp = total / people
print(f"Each person has to pay ${round(pp, 2)}")
