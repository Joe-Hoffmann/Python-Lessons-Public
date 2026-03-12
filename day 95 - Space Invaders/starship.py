import turtle
from laser import Laser

ship_shape = ((0, 0), (2, 2), (20, 6), (20, 10), (22, 10), (22, 16), (20, 16), (20, 18), (8, 18), (20, 18), (20, 20), (32, 20), (32, 10), (34, 10), (34, 6), (32, 6),
              (32, -6), (34, -6), (34, -10), (32, -10), (32, -20), (20, -20), (20, -18), (8, -18), (20, -18), (20, -16), (22, -16), (22, -10), (20, -10), (20, -6), (2, -2))
turtle.register_shape('starship', ship_shape)
#STARTING_POSITION = (0,-375)

class Starship(turtle.Turtle):

    def __init__(self):
        super().__init__()
        self.shape('starship')
        self.color("white")
        self.penup()
        self.teleport(0, -375)
        self.shot_count = 0
        self.laser_list = []
        self.lives = 3
        
    def move_right(self):
        if self.xcor() < 470:
            new_x = self.xcor() + 10
            self.goto(new_x, self.ycor())

    def move_left(self):
        if self.xcor() > -470:
            new_x = self.xcor() - 10
            self.goto(new_x, self.ycor())

    def shoot(self):
        if self.shot_count % 2 == 0:
            self.shot_count += 1
            return self.laser_list.append(Laser(self.xcor() +18, self.ycor() +15))
        else:
            self.shot_count += 1
            return self.laser_list.append(Laser(self.xcor() -18, self.ycor() +15))
    
    def reset(self):
        self.lives -= 1
        self.teleport(0, -375)
