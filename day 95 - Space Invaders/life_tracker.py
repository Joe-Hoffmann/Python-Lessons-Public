import turtle

ALIGNMENT = "Right"
FONT = ("Roboto", 28, "normal")

indicator_shape = ((0,0), (-5, 4), (-10, 12), (-5, 16), (0, 20), (20, 0), (0, -20), (-5, -16), (-10, -12), (-5, -4))
turtle.register_shape('life', indicator_shape)
x_coords = [225, 275, 325]

class Life(turtle.Turtle):

    def __init__(self):
        super().__init__()
        self.life_list = []
        self.color("white")
        self.penup()

    def add_indicator(self):
        for x in x_coords:
            life = Life()
            life.shape('life')
            life.teleport(x, 465)
            self.life_list.append(life)

    def update_tracker(self):
        self.shape('circle')
        self.ht()
        self.teleport(x=200, y=440)
        self.write("Lives: ", align = ALIGNMENT, font = FONT)
    
    def lose_life(self):
        if len(self.life_list) - 1 >= 1:
            self.life_list[len(self.life_list)-1].ht()
            self.life_list.pop(len(self.life_list)-1)
            game_on = True
            return game_on
        else:
            self.life_list[len(self.life_list)-1].ht()
            game_on = False
            return game_on