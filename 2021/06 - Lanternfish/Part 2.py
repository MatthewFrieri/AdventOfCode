with open("Data.txt") as file:

    timers = {0:0, 1:0, 2:0, 3:0, 4:0, 5:0, 6:0, 7:0, 8:0}

    # Set up data list
    data = file.readline().split(",")
    for i, item in enumerate(data):
        timers[int(item)] += 1

    
    days = 256 
    for day in range(days):
        day += 1
        born = timers[0]

        # Move all values left by 1 key
        for i in range(8):
            timers[i] = timers[i + 1]
        
        timers[6] += born
        timers[8] = born
        
    print("After", days, "days...")
    print("TOTAL POPULATION =", sum(timers.values()))