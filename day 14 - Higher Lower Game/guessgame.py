num = 69
guesslimit = 5
trys = 0
endGame = False
while endGame == False:
    print("You have "+str(guesslimit - trys)+" guesses left.")
    guess = input("Guess a number between 1 - 100: ")
    if (guess.isnumeric()):
        guess = int(guess)
        if guess == num:
            endGame = True
        elif guess < num:
            print("That guess was to low!")
        else:
            print("That number is to high!")
    trys += 1
    if ((guesslimit-trys) == 0):
        endGame = True
if guess == num:
    print("You Win!")
else:
    print("You used all "+str(guesslimit)+" guesses")