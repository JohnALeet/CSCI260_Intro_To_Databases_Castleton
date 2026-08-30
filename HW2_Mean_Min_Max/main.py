import csv


def read_values(filename):
    values = []#now we get to see how the sausage is made.

    with open(filename, "r") as file:
        content = csv.DictReader(file)

        for row in content:
            height = float(row["value"])
            values.append(height)

    return values


def calculate_average(values):
    total = 0

    for value in values:
        total += value

    average = total / len(values)

    return average


def calculate_standard_deviation(values, average):
    squared_difference_accumulator = 0

    for value in values:
        difference = value - average
        difference_squared = difference ** 2
        squared_difference_accumulator += difference_squared

    variance = squared_difference_accumulator / len(values) #((xi-x-bar)^2)/n
    standard_deviation = variance ** 0.5 #Square root of ((xi-x-bar)^2)/n

    return standard_deviation


def main():
    values = read_values("primary-time-series.csv")

    values.sort()#Sorts into ascending array.

    average = calculate_average(values)
    standard_deviation = calculate_standard_deviation(values, average)

    min_value = values[0]
    max_value = values[-1]

    print("Average:", round(average, 4))
    print("Standard deviation:", round(standard_deviation, 4))
    print("Minimum:", min_value)
    print("Maximum:", max_value)


main()