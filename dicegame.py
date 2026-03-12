import random
min = 1
max = 6

def diceGame():
    playerName = input("Enter your name: ")
    playerScore = 0
    computerScore = 0
    inPlay = True
    while inPlay:
        player = random.randint(min,max)
        computer = random.randint(min,max)
        print(playerName+ f" got {player}, the Computer got {computer}")
        if(player == computer):
            print("Tie game")
        elif(player > computer):
            print(playerName+ " wins!")
            playerScore += 1
        else:
            print("Computer wins")
            computerScore += 1
        inPlay = input("Roll again? (y or n): ")
        if inPlay != "y" :
            print("Game Over")
            print(playerName+ f" Scored: {playerScore} Computer Scored: {computerScore}")
            break
        elif inPlay == "y":
            continue

diceGame()