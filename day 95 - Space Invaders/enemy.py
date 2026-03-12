import turtle
from random import randrange
from enemy_laser import EnemyLaser


ship_shape = ((0, 0), (-4, 0), (-4, 4), (-8, 8), (-4, 12), (2, 2), (8, 2), (-4, 18), (-14, 8), (-20, 0), (-14, -8), (-4, -18), (8, -2), (2, -2), (-4, -12), (-8, -8), (-4, -4), (-4, 0))
turtle.register_shape('enemy', ship_shape)
x_line = [-400, -300, -200, -100, 0, 100, 200, 300, 400]
y_line = [150, 200, 250, 300, 350, 400]


class Enemy(turtle.Turtle):

    def __init__(self):
        super().__init__()
        self.direction = 0
        self.all_enemies = {}
        self.enemy_lasers = []

    def add_enemy(self):
        for yblock in y_line:
            x_line_list = []
            for xblock in x_line:
                enemy = Enemy()
                enemy.speed(5)
                enemy.shape('enemy')
                enemy.color("white")
                enemy.penup()
                enemy.teleport(xblock,yblock)
                if yblock % 100 == 0:
                    enemy.direction = 1
                x_line_list.append(enemy)
            self.all_enemies[yblock] = x_line_list
        
    def move_right(self):
        new_x = self.xcor() + 15
        self.goto(new_x, self.ycor())

    def move_left(self):
        new_x = self.xcor() - 15
        self.goto(new_x, self.ycor())

    def enemy_movement(self):
        for list in self.all_enemies.values():
            if list == []:
                break
            if list[0].xcor() <= -475 or list[-1].xcor() >= 475:
                for enemy in list:
                    if enemy.direction == 0:
                        enemy.direction = 1
                    else:
                        enemy.direction = 0
            for enemy in list:
                if enemy.direction == 0:
                    enemy.move_left()
                else:
                    enemy.move_right()

    def shoot(self):
        shooter = 0
        for list in self.all_enemies.values():
            if len(list) > 1:
                shooter = randrange(0, (len(list)-1))
                return self.enemy_lasers.append(EnemyLaser(list[shooter].xcor(), list[shooter].ycor() -10))
            elif len(list) == 1:
                return self.enemy_lasers.append(EnemyLaser(list[0].xcor(), list[0].ycor() -10))