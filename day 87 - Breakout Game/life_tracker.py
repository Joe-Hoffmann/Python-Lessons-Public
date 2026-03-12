from turtle import Turtle

ALIGNMENT = "Right"
FONT = ("Roboto", 40, "normal")

class Life(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 3
        self.color("white")
        self.penup()
        self.hideturtle()
        self.update_tracker()

    def update_tracker(self):
        self.clear()
        self.teleport(x=400, y=400)
        self.write(self.score, align = ALIGNMENT, font = FONT)
    
    def lose_life(self):
        self.score -= 1
        self.update_tracker()