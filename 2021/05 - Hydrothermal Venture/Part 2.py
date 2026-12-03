with open("Data.txt") as file:
    values = file.readlines()

    # Set up coordinates master list
    coordinates = []
    size = 0
    for line in values:
        line = line.split(" -> ")
        for i, set in enumerate(line):
            stripped = set.strip().split(",")
            for j, num in enumerate(stripped):
                stripped[j] = int(num)
                if int(num) > size:
                    size = int(num)
            line[i] = stripped
        coordinates.append(line)
    
    # Set up board
    board = []
    size += 1
    for num in range(size):
        row = []
        for num in range(size):
            row.append(".")
        board.append(row)
    
    def display(board):
        for row in board:
            for num in row:
                print(num, end=" ")
            print()
        print()

    def graph(board, x, y):
        if board[y][x] == ".":
            board[y][x] = 1
        else:
            board[y][x] += 1


    # Sorting lines
    horizontal = []
    vertical = []
    diagonal = []
    for set in coordinates:
        p1 = set[0]
        p2 = set[1]
        if p1[0] == p2[0]:
            vertical.append(set)
        elif p1[1] == p2[1]:
            horizontal.append(set)
        elif abs(p1[0] - p2[0]) == abs(p1[1] - p2[1]):
            diagonal.append(set)


    # Graphing lines
    for set in horizontal:
        p1 = set[0]
        p2 = set[1]

        y = p1[1]
        if p1[0] < p2[0]:
            for x in range(p1[0], p2[0]+1):
                graph(board, x, y)
        elif p1[0] > p2[0]:
            for x in range(p2[0], p1[0]+1):
                graph(board, x, y)

    for set in vertical:
        p1 = set[0]
        p2 = set[1]
        
        x = p1[0]
        if p1[1] < p2[1]:
            for y in range(p1[1], p2[1]+1):
                graph(board, x, y)
        elif p1[1] > p2[1]:
            for y in range(p2[1], p1[1]+1):
                graph(board, x, y)

    for set in diagonal:
        p1 = set[0]
        p2 = set[1]

        # Down right
        if p1[0] - p2[0] < 0 and p1[1] - p2[1] < 0:
            for i in range(p2[0] - p1[0] + 1):
                x = p1[0] + i
                y = p1[1] + i
                graph(board, x, y)
        
        # Up right
        elif p1[0] - p2[0] < 0 and p1[1] - p2[1] > 0:
            for i in range(p2[0] - p1[0] + 1):
                x = p1[0] + i
                y = p1[1] - i
                graph(board, x, y)


        # Down left
        elif p1[0] - p2[0] > 0 and p1[1] - p2[1] < 0:
            for i in range(p1[0] - p2[0] + 1):
                x = p2[0] + i
                y = p2[1] - i
                graph(board, x, y)
        
        # Up left
        elif p1[0] - p2[0] > 0 and p1[1] - p2[1] > 0:
            for i in range(p1[0] - p2[0] + 1):
                x = p2[0] + i
                y = p2[1] + i
                graph(board, x, y)


        
    # Counting overlaps
    overlaps = 0
    for row in board:
        for num in row:
            if num != ".":
                if num > 1:
                    overlaps += 1

    display(board)
    print("Intersections:", overlaps)