from turtle import Turtle, Screen
import random

race_started = False
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
screen = Screen()
screen.setup(width = 500, height = 400)
user_bet = screen.textinput("Make your bet!", "Which color turtle would you like to bet on?")
start_line = [-80, -50, -20, 20, 50, 80]
all_turtles = []

for turtle_index in range(0,6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.color(colors[turtle_index])
    new_turtle.penup()
    new_turtle.goto(x = -235, y = start_line[turtle_index])
    all_turtles.append(new_turtle)

if user_bet:
    race_started = True

while race_started == True:
    for turtle in all_turtles:
        if turtle.xcor() > 230:
            winning_color = turtle.pencolor()
            race_started = False
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost. The {winning_color} turtle is the winner.")
        rand_dist = random.randint(0,10)
        turtle.forward(rand_dist)

    
screen.exitonclick()