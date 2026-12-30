# import turtle
# import pandas as pd

# screen = turtle.Screen()
# screen.title("U.S. States Game")

# image = "./day-25-us-states-game-start/blank_states_img.gif"
# screen.addshape(image)
# turtle.shape(image)

# t = turtle.Turtle()
# t.hideturtle()
# t.penup()

# df = pd.read_csv("./day-25-us-states-game-start/50_states.csv")
# so_far = set()

# while len(so_far) < 50:
#     answer_state = screen.textinput(
#         title=f"{len(so_far)}/50 States Correct",
#         prompt="What's another state's name? (Type 'Exit' to quit)"
#     )

#     if answer_state is None or answer_state.title() == "Exit":
#         break

#     answer_state = answer_state.title()
#     states = df[df.state == answer_state]

#     if not states.empty and answer_state not in so_far:
#         so_far.add(answer_state)
#         t.goto(int(states.x.item()), int(states.y.item()))
#         t.write(answer_state, align="center", font=("Arial", 10, "normal"))

# all_states = set(df.state)  # Fixed: singular 'state'
# not_common = list(all_states - so_far)

# dff = pd.DataFrame(not_common, columns=["state"])
# dff.to_csv("states_to_learn.csv", index=False)

# turtle.mainloop()

# a = [2*n for n in range(1, 5)]
# print(a)

# names = ["Alex", "Beth", "Caroline", "Dave", "Eleanor", "Freddie"]

# long_names= [name.upper() for name in names if len(name)>=5]
# print(long_names)
