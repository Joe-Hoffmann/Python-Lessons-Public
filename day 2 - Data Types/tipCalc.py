def tipcalc():
    #A Welcome banner for the program, explains what it does
    print("Welcome to the tip calculator!")
    # Creating a variable to hold the input for the total bill
    bill = int(input("What was the total bill?: $"))
    # A variable to hold the percentage you would like to tip
    perctip = int(input("How much tip would you like to give? 10%, 12%, or 15%: "))
    # A variable to hold the amount of people splitting the bill
    billSplit = int(input("How many people to split the bill?: "))
    # Taking the inputed percent for the tip (currently whole number) and changing it to a real percentage (float) 
    perctip = perctip/100 + 1
    # Calculating the total bill by taking the bill variable and  multiplying by our new percentage
    totalBill = bill * perctip
    # Splitting the bill for the number inputed in billSplit
    eachBill = round(totalBill / billSplit, 2)
    # Printing the bill for each person that is splitting the bill
    print(f"Each person should pay: ${eachBill}")

tipcalc()