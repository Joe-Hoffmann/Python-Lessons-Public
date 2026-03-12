from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Score
from life_tracker import Life
import time

screen = Screen()
screen.setup(width=1000, height=1000)
screen.bgcolor("black")
screen.title("BREAKOUT")
screen.tracer(0)

paddle = Paddle(0, -350)
ball = Ball()
scoreboard = Score()
life_tracker = Life()
all_score_blocks = []
x_line = [-475, -425, -375, -325, -275, -225, -175, -125, -75, -25, 25, 75, 125, 175, 225, 275, 325, 375, 425, 475]
y_line = [125, 150, 175, 200, 225, 250, 275, 300]

for yblock in y_line:
    for xblock in x_line:
        score_block = Turtle(shape='square')
        score_block.shapesize(stretch_wid=1, stretch_len=2)
        score_block.penup()
        if yblock < 175:
            score_block.color('green')
        elif yblock < 225:
            score_block.color('yellow')
        elif yblock < 275:
            score_block.color('orange')
        else:
            score_block.color('red')
        score_block.goto(x=xblock,y=yblock)
        all_score_blocks.append(score_block)

        
screen.listen()
screen.onkey(paddle.paddle_right, "Right")
screen.onkey(paddle.paddle_left, "Left")

game_on = True
ball.reset(paddle.xcor())
while game_on == True:
    screen.update()
    time.sleep(.1)
    ball.move()

    if ball.ycor() > 380:
        ball.bounce(ball.heading(), ball.ycor())

    if ball.xcor() < -475 or ball.xcor() > 475:
        ball.bounce(ball.heading(), ball.ycor())

    if ball.ycor() < -340:
        if ball.distance(paddle) < 40:
            ball.bounce(ball.heading(), ball.ycor())
        else:
            life_tracker.lose_life()
            ball.reset(paddle.xcor())
    
    if ball.ycor() > 115:
        for scoreblock in range(0, len(all_score_blocks) - 1):
            print(len(all_score_blocks))
            print(scoreblock)
            if ball.distance(all_score_blocks[scoreblock]) < 30:
                scoreboard.point()
                ball.bounce(ball.heading(), all_score_blocks[scoreblock].ycor())
                all_score_blocks[scoreblock].ht()
                all_score_blocks.pop(scoreblock)
                break
    
    if len(all_score_blocks) == 0 or life_tracker.score == 0:
        game_on == False
                
    

screen.exitonclick()