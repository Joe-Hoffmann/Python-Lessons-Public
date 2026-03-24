board_positions = {1:' ',2:' ',3:' ',4:' ',5:' ',6:' ',7:' ',8:' ',9:' '}
win_condis = {1:[1,2,3],2:[4,5,6],3:[7,8,9],4:[1,4,7],5:[2,5,8],6:[3,6,9],7:[1,5,9],8:[3,5,7]}

def display_board():
    count=1
    while count != 10:
        print(f' {board_positions[count]} | {board_positions[count+1]} | {board_positions[count+2]}')
        count+=3
        if count == 4 or count == 7:
            print("-----------")

def check_win(player):
    check = ''
    if player == 1:
        check = 'X'
    else:
        check = 'O'
    for win_values in win_condis.values():
        three_in_row = 0
        for position in win_values:
            if board_positions[position] == check:
                three_in_row+=1
                if three_in_row == 3:
                    return True
    return False

def play_game():
    game_over = False
    player_1 = input("Enter player 1's name: ").capitalize()
    player_2 = input("Enter player 2's name: ").capitalize()
    player_turn = 1
    total_turns = 1
    pos_list = []
    while game_over == False:
        display_board()
        if player_turn == 1:  
            while True:
                try:
                    player_choice = int(input(f"{player_1} Enter the number of the position you would like to place an 'X': "))
                    if player_choice in board_positions:
                        if board_positions[player_choice] == ' ':
                            break
                        else:
                            print("That position is not available, please pick another")    
                    else:
                        print("That is not a valid position, please pick a number 1 - 9")
                except ValueError:
                    print("Not a number, please try again")
            board_positions[player_choice] = 'X'
            if check_win(player_turn) == True:
                print(f'{player_1} HAS WON!!!')
                display_board()
                game_over = True
            player_turn+=1
        else:
            while True:
                try:
                    player_choice = int(input(f"{player_2} Enter the number of the position you would like to place an 'O': "))
                    if player_choice in board_positions:
                        if board_positions[player_choice] == ' ':
                            break
                        else:
                            print("That position is not available, please pick another")   
                    else:
                        print("That is not a valid position, please pick a number 1 - 9: ")
                except ValueError:
                    print("Not a number, please try again")             
            board_positions[player_choice] = 'O'
            if check_win(player_turn) == True:
                print(f'{player_2} HAS WON!!!')
                display_board()
                game_over = True
            player_turn = 1
        pos_list.append(player_choice)
        if total_turns > 5:
            board_positions[pos_list[0]] = ' '
            pos_list.pop(0)
        total_turns+=1


play_game()