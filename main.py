from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()


def move_forwards():
    tim.forward(10)


def move_clockwise():
    tim.right(10)


def rotate_counter_clockwise():
    tim.left(10)


def clear_screenn():
    tim.clear()
    tim.home()

screen.listen()
screen.onkey(key="a", fun=rotate_counter_clockwise)
screen.onkey(key="w", fun=move_forwards)
screen.onkey(key="d", fun=move_clockwise)
screen.onkey(key="c", fun=clear_screenn)
screen.exitonclick()
