class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

with open("Data.txt") as file:
    lines = file.readlines()
    for i, line in enumerate(lines): lines[i] = line.strip()
    data = []
    for line in lines:
        row = []
        for item in line:
            row.append(int(item))
        data.append(row)

    def increaseAll(data):
        for i, row in enumerate(data):
            for j, item in enumerate(row):
                data[i][j] += 1
        return data 


    def increaseSides(data, coordinates):
        for coordinate in coordinates:
            i = coordinate[0]
            j = coordinate[1]

            top = i-1
            bottom = i+1
            left = j-1
            right = j+1

            if left == -1:
                left = 99999999999999999999
            if top == -1:
                top = 99999999999999


            try: data[top][left] += 1   # Top Left
            except IndexError: pass
            try: data[top][j] += 1     # Top 
            except IndexError: pass
            try: data[top][right] += 1   # Top Right
            except IndexError: pass
            try: data[i][left] += 1     # Left
            except IndexError: pass
            try: data[i][right] += 1     # Right
            except IndexError: pass
            try: data[bottom][left] += 1   # Bottom Left
            except IndexError: pass
            try: data[bottom][j] += 1     # Bottom
            except IndexError: pass
            try: data[bottom][right] += 1   # Bottom Right
            except IndexError: pass
        return data

    def flash(flashes, data, coordinates):
        for coordinate in coordinates:
            data[coordinate[0]][coordinate[1]] = -99
            flashes += 1
        return flashes, data

    def display(data):
        for row in data:
            for item in row:
                if item == 0:
                    print(f"{bcolors.FAIL}{item}{bcolors.ENDC}", end=" ")
                else:
                    print(item, end=" ")
            print()
        print()

    flashes = 0
    step = 0
    while True:        
        step += 1
        data = increaseAll(data)

        
        done = False
        while not done:

            coordinates = []

            for i, row in enumerate(data):
                for j, item in enumerate(row):
                    if item > 9:
                        coordinates.append((i,j))

            data = increaseSides(data, coordinates)
            flashes, data = flash(flashes, data, coordinates)

           
            done = True
            for row in data:
                for item in row:
                    if item > 9:
                        done = False
                        
        for i, row in enumerate(data):
            for j, item in enumerate(row):
                if item < 0:
                    data[i][j] = 0
                    
        display(data)

        total = 0
        for row in data:
            for item in row:
                total += item
        if total == 0:
            break

    print(f"All the fish flash on step {step}")