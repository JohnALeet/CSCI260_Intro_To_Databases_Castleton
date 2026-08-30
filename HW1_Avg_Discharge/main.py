import csv
#CSV has DictReader, so we can treat each row as a dictionary and access the data by keys.

total = 0 #Summed object
count = 0

with open("primary-time-series.csv", "r") as file:
    content = csv.DictReader(file)

    for row in content:
        height = float(row["value"]) 

        total += height
        count += 1

average = total / count

print(round(average, 4))