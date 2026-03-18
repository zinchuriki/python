import random
from turtle import Turtle
import turtle
import colorgram

screen = turtle.Screen()
all_colors = colorgram.extract('images.jpg', 9999)
turtle.colormode(255)
a = []
for color in all_colors:
    # Access RGB
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b
    a.append((r, g, b))

    # Access how often the color appears (proportion)
    occurrence = round(color.proportion * 100, 4)

    print(f"RGB: ({r}, {g}, {b}) | Occurrence: {occurrence}%")

# Use a very high number to ensure you capture every distinct color found
# colorgram will stop once it has found all unique colors in the image.
start_x = -200
start_y = -200
t = Turtle()
t.penup()
t.goto(start_x, start_y)

for i in range(10):
    for j in range(10):
        t.dot(20, random.choice(a))
        t.forward(50)

    t.setheading(90)  # Face North (Up)
    t.forward(50)  # Move up
    t.setheading(0)  # Face East (Right) again
    t.setx(start_x)
# print(f"Total unique colors found: {len(all_colors)}")
