print("\n\t" + "-" * 40)
print("\n\tWelcome To the Shawarma delivery system!\n")
print("\n\t" + "-" * 40)

bill = 0
size = input("\n\nChoose the Size of your Shawarma [S • M • L]: ")

if size.lower() == 's':
    print("The price for a small is $8 ")
    bill += 8
    side = input("\nDo you want Toum on the side? [y • n]: ")
    if side.lower() == "y":
        print("The price for Toum for Small is an additional $1 ")
        bill += 1

elif size.lower() == 'm':
    print("The price for a medium is $10")
    bill += 10
    side = input("\nDo you want Toum on the side? [y • n]: ")
    if side.lower() == "y":
        print("The price for Toum for Medium is an additional $2 ")
        bill += 2

elif size.lower() == 'l':
    print("The price for a large is $12")
    bill += 12
    side = input("\nDo you want Toum on the side? [y • n]: ")
    if side.lower() == "y":
        print("The price for Toum for Large is an additional $3 ")
        bill += 3

else:
    print("Please select a valid option")

bread = input(
    "\n\nChoose the bread for your Shawarma [Pita • Kubus • Rumali]: ")

if bread.lower() == 'pita':
    print("The price for Pita is an additional $2 ")
    bill += 2

elif bread.lower() == 'kubus':
    print("The price for Kubus is an additional $2")
    bill += 2

elif bread.lower() == 'rumali':
    print("The default bread is Rumali")

else:
    print("Please select a valid option")


print("\n\t" + "-" * 40)
print(f"\n\tYour total Bill Amounts to: ${bill}")
print("\n\t" + "-" * 40)
