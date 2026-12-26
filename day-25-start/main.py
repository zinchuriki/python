import csv
import pandas as pd

# with open("./day-25-start/weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperatures = []
#     for row in data:
#         if row[1] != "temp":  # Skip the header row
#             temperatures.append(int(row[1]))

# print(sum(temperatures)/len(temperatures))

data = pd.read_csv(
    "./day-25-start/2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
cnt_grey = len(data[data["Primary Fur Color"] == "Gray"])
cnt_black = len(data[data["Primary Fur Color"] == "Black"])
cnt_cinnamon = len(data[data["Primary Fur Color"] == "Cinnamon"])
squirrels = {
    "Fur Color": ["Gray", "Cinnamon", "Black"],
    "Count": [cnt_grey, cnt_cinnamon, cnt_black],
}

df = pd.DataFrame(squirrels)
df.to_csv("squirrel_count.csv", index=False)
print(cnt_black)
