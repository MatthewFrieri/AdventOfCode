with open("Data.txt") as file:

    # Set up data list
    data = file.readline()
    timers = data.split(",")
    for i, item in enumerate(timers):
        timers[i] = int(item)


    days = 80
    for day in range(days):
        born = []

        # Subtract 1
        for i, fish in enumerate(timers):
            if fish == 0:
                timers[i] = 6
                
                # Add Fish
                born.append(8)
            else:
                timers[i] = fish-1

        timers = timers + born

    print("After", days, "days there are", len(timers), "lanterfish")