def secret_auction():
    bids_dict = {}
    more_bids = True
    while more_bids == True:
        name = input("What is your name?: ")
        bid = int(input("What is your bid?: $"))
        bids_dict[name]= bid 
        loop = input("Are there any other bidders? Type 'yes' or 'no': ").lower()
        if loop == "no":
            more_bids = False
        else:
            print("\n" * 20)
    find_highest_bid(bids_dict)

def find_highest_bid(bid_dict):
    highest_bid = 0
    bidder_name = ""
    for name in bid_dict:
        bid = bid_dict[name]
        if bid > highest_bid:
            highest_bid = bid
            bidder_name = name
    return print(f"The winner is {bidder_name} with a bid of: ${highest_bid}")
        

secret_auction()