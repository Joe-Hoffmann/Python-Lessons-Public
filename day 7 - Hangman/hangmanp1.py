import random
stages = ['''
 +---+
 |   |
 O   |
/|\  |
/ \  |
     |
========
''','''
 +---+
 |   |
 O   |
/|\  |
/    |
     |
========
''','''
 +---+
 |   |
 O   |
/|\  |
     |
     |
========
''','''
 +---+
 |   |
 O   |
/|   |
     |
     |
========
''','''
 +---+
 |   |
 O   |
 |   |
     |
     |
========
''','''
 +---+
 |   |
 O   |
     |
     |
     |
========
''']

word_list = ["aardvark","baboon","camel"]
chosen_word = random.choice(word_list)
print(chosen_word)
blankdisplay = ""
for letter in chosen_word:
    blankdisplay += "_"
print(blankdisplay)
correct_guess_list = []
incorrect_guess_list = []
lives = 6
end_game = False
while end_game == False:
    display = ""
    guess_letter = input("Guess a letter: ").lower()
    print(guess_letter)
    if guess_letter in chosen_word:
        print("Correct!")
        correct_guess_list.append(guess_letter)
        for letter in chosen_word:
            if letter in correct_guess_list:
                display += letter
            else:
                display += "_"
        print(display)
    else:
        if guess_letter not in incorrect_guess_list:
            incorrect_guess_list.append(guess_letter)
            print("Letter " +guess_letter+" is not in the word, you lose a life")
            lives -= 1
            print(stages[lives])
        else:
            print("You have already guessed letter "+guess_letter+". You have " +str(lives)+ " lives remaining")
    if display == chosen_word:
        print("******************************You WIN!******************************")
        end_game = True
    elif lives == 0:
        print("******************************You LOSE, GAME OVER!******************************")
        end_game = True

    