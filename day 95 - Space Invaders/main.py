from turtle import Turtle, Screen
from starship import Starship
from enemy import Enemy
from score import Score
from life_tracker import Life
import time


screen = Screen()
screen.setup(width=1000, height=1000)
screen.bgcolor("black")
screen.title("Space Invaders")
screen.tracer(2)

ship = Starship()
score = Score()
lives = Life()
lives.add_indicator()
lives.update_tracker()
enemyManager = Enemy()
enemyManager.add_enemy()

screen.listen()
screen.onkeypress(ship.move_left, "a")
screen.onkeypress(ship.move_right, "d")
screen.onkey(ship.shoot, "space")

game_on = True
start_time = time.time()
while game_on == True:
    game_time = time.time()
    enemyManager.enemy_movement()
    shot_interval = 2
    if (game_time - start_time) > 20:
        shot_interval = 1
    elif (game_time - start_time) > 40:
        shot_interval = 0
    if int(game_time - start_time) % 4 < shot_interval:
        enemyManager.shoot()
    for laser in ship.laser_list:
        empty_lists = 0
        for list in enemyManager.all_enemies.values():
            for enemy in list:
                if enemy.distance(laser) < 25:
                    enemy.ht()
                    list.remove(enemy)
                    del enemy
                    laser.ht()
                    score.add_score()
            if len(list) == 0:
                empty_lists += 1
            if empty_lists == 6:
                game_on = False
                break
        laser.move()
    for elaser in enemyManager.enemy_lasers:
        if ship.distance(elaser) < 25:
            game_on = lives.lose_life()
            ship.reset()
            if game_on == False:
                score.game_finished(game=False)
        elaser.move()
    screen.update()
score.game_win_bonus()
score.game_finished(game=True)

# Keep the window open
screen.exitonclick()