from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Roboto", 80, "normal")

class Score(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.teleport(x=0, y=390)
        self.write(self.score, align = ALIGNMENT, font = FONT)
    
    def point(self):
        self.score += 1
        self.update_scoreboard()
    

