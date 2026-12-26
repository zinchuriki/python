import csv

with open("./day-25-start/weather_data.csv") as data_file:
    data = csv.reader(data_file)
    temperatures = []
    for row in data:
        if row[1] != "temp":  # Skip the header row
            temperatures.append(int(row[1]))

print(sum(temperatures)/len(temperatures))
