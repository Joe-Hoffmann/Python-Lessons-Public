import csv
import pandas

weather_data_location = "./100 days of code - Public/day 25 - CSV Data & Pandas/weather_data.csv"

#weather_data_list = open(weather_data_location, "r")
#data = weather_data_list.readlines()
#print(data)
# with open(weather_data_location) as weather_data_list:
#     data = csv.reader(weather_data_list)
#     temperatures = []
#     # for row in data: THIS WAS HER WAY
#     #     if row[1] != "temp":
#     #         temperatures.append(row[1])
#     # print(temperatures)
#     for row in data: #MY WAY
#         for info in row:
#             if info.isnumeric():
#                 temperatures.append(info)
#     print(temperatures)

data = pandas.read_csv(weather_data_location)
#print(data)
print(data["temp"])