from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Arial", 12, "normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.penup()
        self.color("white")
        self.speed("fastest")
        self.goto(x = 0, y = 280)
        self.write("Score = 0", align = ALIGNMENT, font = FONT)
    
    def scoreboard(self):
        self.score += 1
        self.clear()
        self.write(f"SCORE = {self.score}", align = ALIGNMENT, font = FONT)

    def game_over(self):
        self.teleport(x = 0, y = 0)
        self.write("GAME OVER", align =  ALIGNMENT, font = FONT)