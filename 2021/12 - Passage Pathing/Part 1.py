with open("Data.txt") as file:
    lines = file.readlines()
    connected = []
    for line in lines: connected.append(line.strip().split("-"))
    print(connected)


    big = []
    small = []
    # Find big and little caves
    for pair in connected:
        for cave in pair:
            if cave != "start" and cave != "end":
                if cave.isupper() and cave not in big:
                    big.append(cave)
                if cave.islower() and cave not in small:
                    small.append(cave)

    

    print(big)
    print(small)