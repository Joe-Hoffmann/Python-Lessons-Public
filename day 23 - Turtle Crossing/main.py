import time
from turtle import Screen, Turtle
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.title("Frogger")
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move_forward, "Up")

game_is_on = True
loop_count = 1
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.car_movement()

    if loop_count % 6 == 0:
        car_manager.add_cars()
    
    for cars in car_manager.all_cars:
        if player.distance(cars) < 25:
            game_is_on = False
            scoreboard.game_over()
    
    if player.check_finished() == True:
        player.go_to_start()
        scoreboard.scoreboard()
        car_manager.increase_speed()

    loop_count += 1

screen.exitonclick()