age = input("Please enter your age: ") #getting user input and making it an integer
checkage = age.isnumeric() #checking to confirm what was entered was a number
print("Please wait while we confirm your age")
if checkage: #if checkage returns true, it will continue through
    ageint = int(age) #creating integer variable for age to use for the maths
    if ageint >= 21: # checks if the entered age is 21 or older
        print("You entered "+age+" You may enter and are welcome to drink")
    elif ageint >= 18: # checks if the entered age is 18 or older but under 21 due to it passing the first if statement
        print("You entered "+age+" You may enter but cannot drink")
    else: # if it fails the others it defaults here meaning they entered a number under 18
        print("You entered "+age+" You may not enter")    
else: # comes here if what was entered was not a number
    print("You did not enter your age!")
