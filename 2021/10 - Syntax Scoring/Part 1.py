with open("Data.txt") as file:
    data = file.readlines()
    for i, line in enumerate(data): data[i] = line.strip()
    
    start = ["[", "{", "(", "<"]
    end = ["]", "}", ")", ">"]
    illegal = {"]":0, "}":0, ")":0, ">":0}
    for i, line in enumerate(data):
        corrupt = False
        while corrupt == False and len(data[i]) != 0:

            if data[i][0] in end:
                corrupt = True

            data[i] = "".join(data[i].split("[]"))
            data[i] = "".join(data[i].split(r"{}"))
            data[i] = "".join(data[i].split("()"))
            data[i] = "".join(data[i].split("<>"))

            
            # Corrupt
            for j, char in enumerate(data[i]):
                try:    
                    if char in start and data[i][j+1] in end:
                            if start.index(char) != end.index(data[i][j+1]):
                                corrupt = True
                                illegal[data[i][j+1]] += 1
                except IndexError:
                    pass

            # Incomplete
            incomplete = True
            for char in data[i]:
                if char in end:
                    incomplete = False
                    break
            if incomplete:
                break

        if corrupt:
            print("Corrupt")
        elif incomplete:
            print("Incomplete")
        else:
            print("Good", line)
    
    score = 0
    score += illegal["]"] * 57
    score += illegal["}"] * 1197
    score += illegal[")"] * 3
    score += illegal[">"] * 25137
    print(score)