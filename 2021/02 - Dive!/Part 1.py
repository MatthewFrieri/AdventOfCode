with open("Data.txt") as file:
    lines = file.readlines()    
    depth = 0
    horizontal = 0
    
    for i, line in enumerate(lines):
        line = line.strip()
        num = int(line[-1:])

        if "forward" in line:
            horizontal += num

        elif "down" in line:
            depth += num

        elif "up" in line:
            depth -= num        

    length = depth*horizontal
    print(length)