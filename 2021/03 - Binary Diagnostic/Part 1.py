with open("Data.txt") as file:
    lines = file.readlines()    
    gamma = ""
    epsilon = ""
    
    for i in range(len(lines[0])-1):
        ones = 0
        zeros = 0
        for line in lines:
            if int(line[i]) == 1:
                ones += 1
            elif int(line[i]) == 0:
                zeros += 1
        if ones > zeros:
            gamma += "1"
            epsilon += "0"
        else:
            gamma += "0"
            epsilon += "1"
        
    gamma = int(gamma, 2)
    epsilon = int(epsilon, 2)

    print("gamma =", gamma)
    print("epsilon =", epsilon)    
    print("power =", gamma*epsilon)