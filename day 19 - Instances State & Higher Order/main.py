## EVENT LISTENERS LESSON ##

from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

def move_foward():
    tim.forward(5)

def turn_right():
    tim.right(5)

def turn_left():
    tim.left(5)

def move_back():
    tim.back(5)

def clear():
    tim.reset()

screen.listen()
screen.onkeypress(key = "w", fun = move_foward)
screen.onkeypress(key = "s", fun = move_back)
screen.onkeypress(key = "a", fun = turn_left)
screen.onkeypress(key = "d", fun = turn_right)
screen.onkey(key = "q", fun = clear)
screen.exitonclick()