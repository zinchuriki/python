from turtle import Turtle


STARTING_POSITION = (0, -280)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self):
        super().__init__(shape="turtle")  # Sets the shape during initialization
        self.penup()
        self.goto(0, -280)

    def move(self):
        self.sety(self.ycor() + MOVE_DISTANCE)
