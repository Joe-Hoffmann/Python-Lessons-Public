from turtle import Turtle

class Paddle(Turtle):

    def __init__(self, x, y):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=1, stretch_len=5)
        self.penup()
        self.teleport(x,y)
        
    def paddle_right(self):
        new_x = self.xcor() + 20
        self.goto(new_x, self.ycor())

    def paddle_left(self):
        new_x = self.xcor() - 20
        self.goto(new_x, self.ycor())