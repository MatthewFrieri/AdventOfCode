with open("Data.txt") as file:
    data = file.readlines()
    outputs = []

    # Set up lists
    for i, line in enumerate(data):
        data[i] = line.split(" ")
        data[i][-1] = data[i][-1].strip()
        outputs.append(data[i][11:])
        del data[i][10:]


    unique = 0
    for line in outputs:
        for digit in line:
            if len(digit) == 2 or len(digit) == 3 or len(digit) == 4 or len(digit) == 7:
                unique += 1


    print("There are", unique, "1s, 4s, 7s, and 8s")


# Numbers  0, 1, 2, 3, 4, 5, 6, 7, 8, 9
# Segments 6, 2, 5, 5, 4, 5, 6, 3, 7, 6 

# Unique numbers
# 1, 4, 7, 8

# acedgfb cdfbe gcdfa fbcad dab cefabd cdfgeb eafb cagedb ab
#    7      5     5     5    3    6      6      4     6    2
#    8                       7                  4          1

# cdfeb fcadb cdfeb cdbaf