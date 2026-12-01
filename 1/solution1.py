import math

with open("input.txt", "r") as file:
    list = [int(line.strip()) for line in file]

    histogram = {}
    for num in list:
        if num not in histogram:
            histogram[num] = 1
        else:
            histogram[num] += 1

    print(math.prod(sorted(histogram, key=histogram.get, reverse=True)[:3]))
