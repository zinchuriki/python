from turtle import Turtle

FONT = ("Courier", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        # Load the high score when the game starts
        try:
            with open("data.txt", mode="r") as data:
                self.high_score = int(data.read())
        except (FileNotFoundError, ValueError):
            self.high_score = 1

        self.hideturtle()
        self.penup()
        self.goto(-280, 250)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Level: {self.level}  High Score: {self.high_score}", align="left", font=FONT)

    def increase_level(self):
        self.level += 1
        if self.level > self.high_score:
            self.high_score = self.level
            with open("data.txt", mode="w") as data:
                data.write(str(self.high_score))
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.write("GAME OVER", align="center", font=FONT)
