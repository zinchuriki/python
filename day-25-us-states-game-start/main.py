import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("U.S. States Game")

image = "./day-25-us-states-game-start/blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)


t = turtle.Turtle()
t.hideturtle()  # Hides the arrow icon
t.penup()
answer = 0
df = pd.read_csv("./day-25-us-states-game-start/50_states.csv")

so_far = set()
while (answer < 50):
    answer_state = screen.textinput(
        title="Guess the State", prompt="What's another state's name?")
    answer_state = answer_state.title()
    states = df[df.state == answer_state]
    if not states.empty:
        if answer_state in so_far:
            continue
        answer += 1
        so_far.add(answer_state)
        t.goto(int(states.x.item()), int(states.y.item()))
        t.write(f"{answer_state}", align="center",
                font=("Arial", 10, "normal"))


# print(answer_state)

turtle.mainloop()
