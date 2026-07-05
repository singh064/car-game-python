from car_manager import COLORS

STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280
from turtle import Turtle


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(STARTING_POSITION)
        self.color("Black")
        self.setheading(90)

    def move_up(self):
        self.forward(MOVE_DISTANCE)

    def is_at_finishline(self):
        if self.ycor()>FINISH_LINE_Y:
            return True
        else:
            return False

    def go_to_starting_position(self):
        self.goto(STARTING_POSITION)