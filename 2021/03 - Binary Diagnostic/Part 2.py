with open("Data.txt") as file:
    oxygen = file.readlines()    
    
    for i, line in enumerate(oxygen):
        oxygen[i] = line.strip()

    co2 = oxygen.copy()


    def find_majority(lines, index):
        ones = 0    
        zeros = 0
        for item in lines:
            if int(item[index]) == 1:
                ones += 1
            elif int(item[index]) == 0:
                zeros += 1
        
        if ones >= zeros:
            return "ones"
        else:
            return "zeros"

    # Oxygen
    for j in range(len(oxygen[0])):
        majority = find_majority(oxygen, j)
        print("majority =", majority)

        if len(oxygen) == 1:
            break

        for i in range(len(oxygen)-1, -1, -1):
            # i from 999 to 0

            if majority == "ones":
                # Remove starting with 0 
                if oxygen[i][j] == "0":
                    oxygen.remove(oxygen[i])

            elif majority == "zeros":
                #Remove starting with 1
                if oxygen[i][j] == "1":
                    oxygen.remove(oxygen[i])

    # CO2
    for j in range(len(co2[0])):
        majority = find_majority(co2, j)
        print("majority =", majority)
        
        if len(co2) == 1:
            break

        for i in range(len(co2)-1, -1, -1):
            # i from 999 to 0

            if majority == "ones":
                # Remove starting with 0 
                if co2[i][j] == "1":
                    co2.remove(co2[i])

            elif majority == "zeros":
                #Remove starting with 1
                if co2[i][j] == "0":
                    co2.remove(co2[i])

    oxygen = int(oxygen[0], 2)
    co2 = int(co2[0], 2)
    lifeSupport = oxygen*co2
    print(lifeSupport)