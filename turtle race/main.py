from turtle import Turtle, Screen

# tim = Turtle(shape="turtle")
screen = Screen()
screen.setup(width=500, height=700)
colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
turtles = []
y = 300
for i in range(7):
    t = Turtle(shape="turtle")
    t.color(colors[i])
    t.penup()
    t.goto(-240, y)
    y -= 100
    turtles.append(t)

screen.exitonclick()
