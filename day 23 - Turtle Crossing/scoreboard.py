from turtle import Turtle

ALIGNMENT = "left"
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.level = 1
        self.hideturtle()
        self.penup()
        self.color("black")
        self.speed("fastest")
        self.goto(x = -280, y = 265)
        self.write("Level: 1", align = ALIGNMENT, font = FONT)
    
    def scoreboard(self):
        self.level += 1
        self.clear()
        self.write(f"Level: {self.level}", align = ALIGNMENT, font = FONT)

    def game_over(self):
        self.teleport(x = 0, y = 0)
        self.write("GAME OVER", align = "center", font = FONT)