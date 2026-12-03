def display(paper):
    for row in paper:
        for item in row:
            print(item, end=" ")
        print()

with open("Data.txt") as file:
    lines = file.readlines()
    for i, line in enumerate(lines): lines[i] = line.strip()

    coordinates = []
    folds = []
    for i, line in enumerate(lines):
        if i < lines.index(""):
            coordinates.append(line)
        elif i > lines.index(""):
            folds.append(line)

    width = 0
    height = 0
    # Format coordinates
    for i, line in enumerate(coordinates):
        coordinate = line.split(",")
        x = int(coordinate[0])
        y = int(coordinate[1])
        if x > width:
            width = x
        if y > height:
            height = y

        coordinates[i] = [x, y]
    width += 1
    height += 1

    # Format instructions
    for i, fold in enumerate(folds):
        fold = fold.split("=")
        folds[i] = [fold[0][-1:], int(fold[1])]
  
    
   
    for fold in folds:
        print(f"FOLD IS {fold}")
        line = fold[1]
        if fold[0] == "x":
            for pair in coordinates:
                if pair[0] > line:
                    pair[0] = line-(pair[0]-line)
        elif fold[0] == "y":
            for pair in coordinates:
                if pair[1] > line:
                    pair[1] = line-(pair[1]-line)
        



    print(len(coordinates))

    # Remove duplicates
    points = []
    for pair in coordinates:
        if pair not in points:
            points.append(pair)


    width, height = 90, 15

    # Create paper
    paper = []
    for y in range(height):
        row = []
        for x in range(width):
            if [x, y] in points:
                row.append("O")
            else:
                row.append(" ")
        paper.append(row)
    
    display(paper)


    # 692 to0o high