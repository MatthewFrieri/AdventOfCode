with open("Data.txt") as file:
    lines = file.readlines()    
    increases = 0
    decreases = 0
    
    for i, line in enumerate(lines):
        if i == 0:
            continue
        if int(line) > int(lines[i-1]):
            increases += 1
        else:
            decreases += 1
    print(increases, decreases)