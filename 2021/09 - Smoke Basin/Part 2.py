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

def biggerSides(data, i, j):
    points = []

    num = int(data[i][j])
    lowI=None
    upI=None
    lowJ=None
    upJ=None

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
        top = -1
    try:
        bottom = int(data[upI][j])
    except TypeError:
        bottom = -1
    try:
        left = int(data[i][lowJ])
    except TypeError:
        left = -1
    try:
        right = int(data[i][upJ])
    except TypeError:
        right = -1

    if num < top:
        points.append((lowI, j))
    if num < bottom:
        points.append((upI, j))
    if num < left:
        points.append((i, lowJ))
    if num < right:
        points.append((i, upJ))
    return points

with open("Data.txt") as file:
    data = file.readlines()
    for i, line in enumerate(data): data[i] = line.strip()

    allBasins = []
    top3Basins = []
    coordinates = []
    for i, row in enumerate(data):
        for j, num in enumerate(row):

            num = int(num)
            lowI=None
            upI=None
            lowJ=None
            upJ=None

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
                points = biggerSides(data, i, j)
                
                setBasins = [(i, j)]

                # Larger sides... i hate this so much :(
                for p in points:
                    if data[p[0]][p[1]] != "9":
                        allBasins.append(p)
                        if p not in setBasins:
                            setBasins.append(p)
                        p2 = biggerSides(data, p[0], p[1])

                        for p in p2:
                            if data[p[0]][p[1]] != "9":
                                allBasins.append(p)
                                if p not in setBasins:
                                    setBasins.append(p)
                                p3 = biggerSides(data, p[0], p[1])

                                for p in p3:
                                    if data[p[0]][p[1]] != "9":
                                        allBasins.append(p)
                                        if p not in setBasins:
                                            setBasins.append(p)
                                        p4 = biggerSides(data, p[0], p[1])

                                        for p in p4:
                                            if data[p[0]][p[1]] != "9":
                                                allBasins.append(p)
                                                if p not in setBasins:
                                                    setBasins.append(p)
                                                p5 = biggerSides(data, p[0], p[1])

                                                for p in p5:
                                                    if data[p[0]][p[1]] != "9":
                                                        allBasins.append(p)
                                                        if p not in setBasins:
                                                            setBasins.append(p)
                                                        p6 = biggerSides(data, p[0], p[1])

                                                        for p in p6:
                                                            if data[p[0]][p[1]] != "9":
                                                                allBasins.append(p)
                                                                if p not in setBasins:
                                                                    setBasins.append(p)
                                                                p7 = biggerSides(data, p[0], p[1])

                                                                for p in p7:
                                                                    if data[p[0]][p[1]] != "9":
                                                                        allBasins.append(p)
                                                                        if p not in setBasins:
                                                                            setBasins.append(p)
                                                                        p8 = biggerSides(data, p[0], p[1])

                                                                        for p in p8:
                                                                            if data[p[0]][p[1]] != "9":
                                                                                allBasins.append(p)
                                                                                if p not in setBasins:
                                                                                    setBasins.append(p)                                                         

                top3Basins.append(setBasins)                        

    top3Basins.sort(key=lambda x: len(x), reverse=True)

    # Display
    for i, row in enumerate(data):
        for j, num in enumerate(row):
            if (i, j) in coordinates:
                print(f"{bcolors.FAIL}{bcolors.BOLD}{num}{bcolors.ENDC}", end="")
            elif (i, j) in top3Basins[0]:
                print(f"{bcolors.OKGREEN}{bcolors.BOLD}{num}{bcolors.ENDC}", end="")
            elif (i, j) in top3Basins[1] or (i, j) in top3Basins[2]:
                print(f"{bcolors.HEADER}{bcolors.BOLD}{num}{bcolors.ENDC}", end="")
            elif (i, j) in allBasins:
                print(f"{bcolors.OKBLUE}{bcolors.BOLD}{num}{bcolors.ENDC}", end="")
            else:
                print(f"{bcolors.WARNING}{num}{bcolors.ENDC}", end="")
        print()

print(len(top3Basins[0])*len(top3Basins[1])*len(top3Basins[2]))