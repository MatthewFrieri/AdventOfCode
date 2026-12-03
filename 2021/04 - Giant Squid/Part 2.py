with open("Data.txt") as file:
    
    # Set up draw numbers
    pool = file.readline(-1)
    
    pool = file.split(",")
    
    for i, num in enumerate(pool):
        num = int(num.strip())
        pool[i] = num

    # Set up tables

    data = file.readlines()
    del data[0]

    boards = []
    board = [] 
    for row in data:
        if row == "\n":
            boards.append(board)
            board = []
        else:
            board.append(row)    

    tables = []
    for board in boards:
        rows = []
        for row in board:
            
            nums = row.split(" ")
            
            # Delete empty spaces caused by single digits
            for num in nums:
                if not num:
                    nums.remove(num)
            # Deletes \n
            for i, num in enumerate(nums):
                nums[i] = int(num.strip())

            rows.append(nums)
        tables.append(rows)


    def display(tables):
        for table in tables:
            for row in table:
                print()
                for num in row:
                    print(num, end=" ")
            print()


    def check_win(table):
        for row in table:
            if row == ['X', 'X', 'X', 'X', 'X']:
                return True
        
        for i in range(5):
            col = []
            for row in table:
                col.append(row[i])
            if col == ['X', 'X', 'X', 'X', 'X']:
                return True

        return False

    def find_loser(tables):
        for card, table in enumerate(tables):
            complete = False
            for row in table:
                if row == ['X', 'X', 'X', 'X', 'X']:
                    complete = True         
            for i in range(5):
                col = []
                for row in table:
                    col.append(row[i])
                if col == ['X', 'X', 'X', 'X', 'X']:
                    complete = True
            if not complete:
                return table, card+1

    def score(table):
        total = 0
        for row in table:
            for num in row:
                if num != "X":
                    total += num
        return total


    winner = False
    for j, draw in enumerate(pool):

        complete = 0
        for card, table in enumerate(tables):        
            if check_win(table):
                complete += 1

        if complete == len(tables)-1:
            break

        for table in tables:        
    
            for row in table:
                for i, num in enumerate(row):
                    if num == draw:
                        row[i] = "X"


    loser, card = find_loser(tables)    
    for j, draw in enumerate(pool):
        for row in loser:
            for i, num in enumerate(row):
                if num == draw:
                    row[i] = "X"

        if check_win(loser):
            break

    total = (score(loser))*draw

    print("Losing Card:", card)
    print("Sum:", score(loser))
    print("Last Draw:", draw)
    print("Score:", total)
    display([loser])