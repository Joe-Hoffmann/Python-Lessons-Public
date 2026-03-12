import random

card_list = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def test():
    player_hand = []
    dealer_hand = []
    play = "Y"
    play = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").capitalize()
    while play == "Y":
        player_hand_score = 0
        dealer_hand_score = 0
        player_hand = random.choices(card_list, k= 2)
        dealer_hand = random.choices(card_list, k = 1)
        player_hand_score += sum(player_hand)
        dealer_hand_score += sum(dealer_hand)
        hit_or_stay = "Y"
        if player_hand_score > 21 and 11 in player_hand: #Checking for the dooble Aces right off the bat
            player_hand.remove(11) #Removes the first 11 found in the player hand
            player_hand.append(1) #Adds 1 to the player hand
            player_hand_score = sum(player_hand)
        while player_hand_score < 21 and hit_or_stay == "Y": #Looping while player score is less than 21 and wanting to draw cards
            print(f"Your cards are: {player_hand}, current score: {player_hand_score}")
            print(f"The dealers card is: {dealer_hand}")
            hit_or_stay = input("Type 'Y' to get another card, type 'N' to pass: ").capitalize()
            if hit_or_stay == "Y": #If player wants to pull another card
                player_hand += random.choices(card_list, k= 1) #Adding a new card to the player hand
                player_hand_score = sum(player_hand) #Updating player hand total
                if player_hand_score > 21 and 11 in player_hand:#Player hand over 21 but has Aces in hand
                    player_hand.remove(11) #Removes the first 11 found in the player hand
                    player_hand.append(1) #Adds 1 to the player hand
                    player_hand_score = sum(player_hand) #Updating player hand total
                elif player_hand_score > 21:
                    print(f"Your final hand is: {player_hand}, final score: {player_hand_score}")
                    print("You Bust, You Lose.")
            elif hit_or_stay == "N":
                while dealer_hand_score < 15:
                   dealer_hand += random.choices(card_list, k = 1)
                   dealer_hand_score = sum(dealer_hand)
                print(f"Your final hand is: {player_hand}, final score: {player_hand_score}")
                print(f"The dealers final hand is: {dealer_hand}, final score: {dealer_hand_score}")
                if player_hand_score > dealer_hand_score and dealer_hand_score <= 21:
                    print("You WIN!")
                elif player_hand_score < dealer_hand_score and dealer_hand_score <= 21:
                    print("Dealer wins.")
                elif dealer_hand_score > 21:
                    print("Dealer busts. You WIN!")
            else:
                while hit_or_stay != "Y" or hit_or_stay != "N":
                    hit_or_stay = input("Type 'Y' to get another card, type 'N' to pass: ").capitalize()
        play = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").capitalize()    
test()