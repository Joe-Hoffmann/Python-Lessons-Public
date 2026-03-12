#Coffee Machine Program

#1. Makes 3 hot flavors: Espresso, Latte, and Cappuccino

#Reqs for flavors
#Espresso: 50ml Water and 18g coffee. Priced at $1.50
#Latte: 200ml Water, 24g coffee, 150ml milk. Priced at $2.50
#Cappuccino: 250ml water, 24g coffee, and 100ml milk. Priced at $3.00

#2. Coffee machine has resources to manage, contains 300ml water, 200ml milk, and 100g coffee

#3. Coin Operated: 4 types of coins. Penny, Nickel, Dime, and Quarter

#4. Print report with resources remaining, type 'report' to see materials
# Check resources sufficient for drinks
# Process coins and give change
# Refunds money if not enough is given
# 


MENU = {
    "Espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "Latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "Cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "Water": 300,
    "Milk": 200,
    "Coffee": 100,
    "Money": 0
}

def process_purchase(quarters, dimes, nickels, pennys, order):
    total_received = ((quarters * .25)+(dimes * .1)+(nickels * .05)+(pennys * .01))
    drink_cost = MENU[order]["cost"]
    change = total_received - drink_cost
    if change > 0:
        print(f"Here is ${change:.2f} in change.\nHere is your {order}, Enjoy!")
        resources["Money"] += drink_cost
        resources["Water"] -= MENU[order]["ingredients"]["water"]
        resources["Coffee"] -= MENU[order]["ingredients"]["coffee"]
        if order != "Espresso":
            resources["Milk"] -= MENU[order]["ingredients"]["milk"]
    elif change == 0:
        print(f"Here is your {order}, Enjoy!")
        resources["Money"] += drink_cost
        resources["Water"] -= MENU[order]["ingredients"]["water"]
        resources["Coffee"] -= MENU[order]["ingredients"]["coffee"]
        if order != "Espresso":
            resources["Milk"] -= MENU[order]["ingredients"]["milk"]
    else:
        print("Sorry that's not enough money. Money refunded")

def report():
    for k in resources:
        if k == "Coffee":
            print(f"{k}: {resources[k]}g")
        elif k == "Money":
            print(f"{k}: ${resources[k]:.2f}")
        else:
            print(f"{k}: {resources[k]}ml")

def get_order():
    order = input("What would you like? (Espresso/Latte/Cappuccino): ").capitalize()
    while order == "Report":
        report()
        order = input("What would you like? (Espresso/Latte/Cappuccino): ").capitalize()
    if order == "Off":
        machine_online = False
        return machine_online
    return order

def check_resources(order):
    check_water = resources["Water"] > MENU[order]["ingredients"]["water"]
    check_coffee = resources["Coffee"] > MENU[order]["ingredients"]["coffee"]
    if order != "Espresso":
        check_milk = resources["Milk"] > MENU[order]["ingredients"]["milk"]
    if check_water == True:
        if check_coffee == True:
            if order == "Espresso":
                return True
            else:
                if check_milk == True:
                    return True
                else:
                    return False
        else:
            return False
    else:
        return False


machine_online = True
while machine_online == True:
    order = get_order()
    if order == False:
        break
    while check_resources(order) == False:
        print("Sorry, the coffee machines does not have enough resources for that drink")
        get_order()
    print("Please insert coins.")
    quarters = int(input("How many quarters?: "))
    dimes = int(input("How many dimes?: "))
    nickels = int(input("How many nickels?: "))
    pennys = int(input("How many pennys?: "))
    process_purchase(quarters, dimes, nickels, pennys, order)
