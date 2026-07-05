import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()


player=Player()
screen.onkey(player.move_up,"s")
scoreboard = Scoreboard()
car_manager=CarManager()

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_car()
    car_manager.car_move()


    for car in car_manager.all_cars:
        if car.distance(player) < 28:
            game_is_on=False
            scoreboard.game_over()


    if player.is_at_finishline():
        player.go_to_starting_position()
        car_manager.level_up()
        scoreboard.increase_level()





screen.exitonclick()


