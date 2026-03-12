import pandas
import turtle


states_file_location = "./100 days of code - Public/day 25 - CSV Data & Pandas/US States Game/50_states.csv"
states_image_location = "./100 days of code - Public/day 25 - CSV Data & Pandas/US States Game/blank_states_img.gif"

screen = turtle.Screen()
screen.title("U.S. States Game")
screen.addshape(states_image_location)
turtle.shape(states_image_location)
states_data = pandas.read_csv(states_file_location)
states_list = states_data["state"].to_list()
correct_guesses = []
player_score = 0
game_on = True
while game_on == True:
    guess = screen.textinput(title=f"{player_score}/50 Guess the States", prompt="Enter a States name: ").title()
    if guess in states_list:
        if guess not in correct_guesses:
            t = turtle.Turtle()
            t.hideturtle()
            t.penup()
            answer = states_data[states_data["state"] == guess]
            t.goto(answer.x.item(),answer.y.item())
            t.write(guess)
            player_score += 1
            correct_guesses.append(guess)
    if player_score == 50 or guess == "Exit":
        game_on = False
        missed_states = [state for state in states_list if state not in correct_guesses] #List comprehension
        # for state in states_list:
        #     if state not in correct_guesses:
        #         missed_states.append(state)
        new_data = pandas.DataFrame(missed_states)
        new_data.to_csv("./100 days of code - Public/day 25 - CSV Data & Pandas/US States Game/missed states.csv")
  
# def get_mouse_click_coor(x,y): #She used this to get the coordinates in the csv file
#     print(x,y)

# turtle.onscreenclick(get_mouse_click_coor)




