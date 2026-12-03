with open("Data.txt") as file:
    data = file.readline().split(",")
    for i, num in enumerate(data): data[i] = int(num)
    
    bestPosition = (0, 9999999999)
    for position in range(min(data), max(data)+1):
        fuel = 0

        for num in data:
            fuel += abs(num - position)

        if fuel < bestPosition[1]:
            bestPosition = (position, fuel)

    print("At the best POSITION of", bestPosition[0])
    print("The FUEL cost is", bestPosition[1])