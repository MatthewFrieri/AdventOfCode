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
    data = file.readlines()
    for i, line in enumerate(data): data[i] = line.strip()

    coordinates = []
    depths = []
    for i, row in enumerate(data):
        for j, num in enumerate(row):


            num = int(num)
            lowI=0.1
            upI=0.1
            lowJ=0.1
            upJ=0.1

            if i != 0:
                lowI = i-1
            if i != len(data)-1:
                upI = i+1
            if j != 0:
                lowJ = j-1
            if j != len(row)-1:
                upJ = j+1           

            try:
                top = int(data[lowI][j])
            except TypeError:
                top = 10
            try:
                bottom = int(data[upI][j])
            except TypeError:
                bottom = 10
            try:
                left = int(data[i][lowJ])
            except TypeError:
                left = 10
            try:
                right = int(data[i][upJ])
            except TypeError:
                right = 10


            if num < top and num < bottom and num < left and num < right:
                coordinates.append((i, j))
                depths.append(num)




    for i, row in enumerate(data):
        for j, num in enumerate(row):
            
            if (i, j) in coordinates:
                print(f"{bcolors.FAIL}{bcolors.BOLD}{num}{bcolors.ENDC}", end="")
            
            else:
                print(f"{bcolors.WARNING}{num}{bcolors.ENDC}", end="")
        print()

    for i, num in enumerate(depths):
        depths[i] += 1
    print(sum(depths))

