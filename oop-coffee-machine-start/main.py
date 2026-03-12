from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee_machine = CoffeeMaker() #Creating object from Class
money_machine = MoneyMachine() #Creating object from Class
menu = Menu() #Creating object from Class
is_on = True

while is_on: #While loop to check whether the machine is on, 
    options = menu.get_items() #Getting list of drinks and assigning to a variable
    choice = input(f"What would you like? ({options}): ")  #Getting the users order
    if choice == "off": #If the user enters "off", it will break the loop and end the program
        is_on = False
    elif choice == "report": #If the user enters "report", it will print a report of the resources, water, milk, coffee, and money
        coffee_machine.report()
        money_machine.report()
    else:
        drink = menu.find_drink(choice) #Takes the user input and gets the associated resources
        if coffee_machine.is_resource_sufficient(drink) == True and money_machine.make_payment(drink.cost):
            #The above checks if there are enough resources available in the machine and if the user enters enough coins
            coffee_machine.make_coffee(drink)
            #This then removes the resources, adds the coins, returns change, and gives your drink


