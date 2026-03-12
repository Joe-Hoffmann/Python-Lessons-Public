from turtle import Turtle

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
        self.teleport(x=-300, y=440)
        self.write(f"Score: {self.score}", align = "Center", font = ("Roboto", 28, "normal"))
    
    def add_score(self):
        self.score += 25
        self.update_scoreboard()
    
    def game_win_bonus(self):
        self.score += 650
        self.update_scoreboard()

    def game_finished(self, game):
        win_or_lose = ''
        if game == False:
            win_or_lose = "You Lose"
            self.color('Red')
        else:
            win_or_lose = 'You Win'
            self.color('Green')
        self.clear()
        self.teleport(x= 0, y=-100)
        self.write(f"Total Score: {self.score}\n      {win_or_lose}", align = "Center", font = ("Roboto", 72, "normal"))