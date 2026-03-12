import random

def gamePlay():
    inPlay = True
    playerScore = 0
    computerScore = 0
    rpslist = ["Rock","Paper","Scissors"]
    playerName = input("Enter your name: ")
    while inPlay:
        player = input("Enter Rock, Paper, or Scissors: ")
        computer = random.choice(rpslist).capitalize()
        if player in rpslist:
            print(playerName+ f" picked {player}, the Computer picked {computer}")
            if player == computer:
                print("It was a Tie!")
            elif player == "Rock" and computer == "Scissors":
                print(playerName+ " wins!")
                playerScore += 1
            elif player == "Paper" and computer == "Rock":
                print(playerName+ " wins!")
                playerScore += 1
            elif player == "Scissors" and computer == "Paper":
                print(playerName+ " wins!")
                playerScore += 1
            else:
                print("Computer wins")
                computerScore += 1
        else:
            print("Invalid Input")
            break
        inPlay = input("Play again? (y or n): ")
        if inPlay != "y" :
            print("Game Over")
            print(playerName+ f" Scored: {playerScore} Computer Scored: {computerScore}")
            break

gamePlay()