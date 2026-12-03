with open("Data.txt") as file:
    lines = file.readlines()    
    depth = 0
    horizontal = 0
    aim = 0
    
    for i, line in enumerate(lines):
        line = line.strip()
        num = int(line[-1:])

        if "forward" in line:
            horizontal += num
            depth += aim*num

        elif "down" in line:
            aim += num

        elif "up" in line:
            aim -= num        

    length = depth*horizontal
    print(length)