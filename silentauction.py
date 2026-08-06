import os

auction = {}
more = True
while more == True:
    name = input("\n\nEnter your Bidder name: ")
    bid = int(input("Enter your Bidding Amount: $"))
    auction[name] = bid
    option = input("Are there any more bidders?").lower()
    if option != "yes":
        print("Thank you for Bidding!")
        more = False
    else:
        more = True
        os.system("clear")

winner = ""
winbid = 0
# for i in auction:
#     amount = auction[i]
#     if amount > winbid:
#         winbid = amount
#         winner = i
# try to work it out this way usually
winner = max(auction, key=auction.get)
winbid = auction[winner]
# specific code fetched from stack overflow

print(f"The winner of this Auction is {winner} with a Bid of ${winbid}")
