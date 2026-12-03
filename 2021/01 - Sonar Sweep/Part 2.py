with open("Data.txt") as file:
    lines = file.readlines()    
    increases = 0
    decreases = 0
    
    for i, line in enumerate(lines):
        if i == 0:
            print("N/A")
            continue

        try:
            first = int(lines[i]) + int(lines[i+1]) + int(lines[i+2])
            second = int(lines[i-1]) + int(lines[i]) + int(lines[i+1])
            print(first, end=" ")

            if first > second:
                increases += 1
                print("increase")
            
            elif first == second:
                print("no change")
            
            else:
                decreases += 1
                print("decrease")

        except IndexError:
            print("pass")

    print(increases, decreases)