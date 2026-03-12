from art import num_guessing_art
import random

#My Creation
def test():
    print(num_guessing_art())
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    num_to_guess = random.randint(1, 100)
    player_guess = 0
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ")
    if difficulty == "easy":
        lives = 10
    elif difficulty == "hard":
        lives = 5
    while lives != 0 and num_to_guess != player_guess:
        player_guess = int(input("Make a guess: "))
        if player_guess > num_to_guess:
            lives -= 1
            print("Too high.\nGuess again.")
            print(f"You have {lives} attempts remaining to guess the number")
        elif player_guess < num_to_guess:
            lives -= 1
            print("Too low.\nGuess again.")
            print(f"You have {lives} attempts remaining to guess the number")
        else:
            print(f"You got it! The answer was {num_to_guess}.")
    if lives == 0:
        print("You've run out of guesses, you lose")

test()

#Her creation
# from random import randint


# EASY_LEVEL_TURNS = 10
# HARD_LEVEL_TURNS = 5
# def check_answer(user_guess, actual_answer, turns):
#     if user_guess > actual_answer:
#         print("Too high.")
#         return turns - 1
#     elif user_guess < actual_answer:
#         print("Too low.")
#         return turns - 1
#     else:
#         print(f"You got it! The answer was {actual_answer}.")

# def set_difficulty():
#     level = input("Choose a difficulty. Type 'easy' or 'hard': ")
#     if level == "easy":
#         return EASY_LEVEL_TURNS
#     else:
#         return HARD_LEVEL_TURNS
    
# def game():
#     print("Welcome to the Number Guessing Game!")
#     print("I'm thinking of a number between 1 and 100.")
#     answer = randint(1,100)
#     turns = set_difficulty()
#     guess = 0
#     while guess != answer:
#         guess = int(input("Make a guess: "))
#         turns = check_answer(guess, answer, turns)
#         print(f"You have {turns} attempts remaining to guess the number")
#         if turns == 0:
#             print("You've run out of guesses, you lose")
#             return
#         elif guess != answer:
#             print("Guess again.")