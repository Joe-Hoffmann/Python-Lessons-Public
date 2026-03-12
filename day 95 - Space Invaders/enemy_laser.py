from turtle import Turtle

MOVEMENT = 50

class EnemyLaser(Turtle):
    
    def __init__(self,x,y):
        super().__init__()
        self.teleport(x,y)
        self.seth(270)
        self.shape("square")
        self.shapesize(stretch_wid=.1, stretch_len=2)
        self.color("red")
        self.penup()
        
    def move(self):
        self.forward(MOVEMENT)