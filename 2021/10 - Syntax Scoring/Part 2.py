with open("Data.txt") as file:
    data = file.readlines()
    for i, line in enumerate(data): data[i] = line.strip()
    
    start = ["[", "{", "(", "<"]
    end = ["]", "}", ")", ">"]
    incompletes = []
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
                except IndexError:
                    pass

            # Incomplete
            incomplete = True
            for char in data[i]:
                if char in end:
                    incomplete = False
                    break
            if incomplete:
                incompletes.append(data[i])
                break

    scores = []
    for line in incompletes:
        line = line[::-1]
        score = 0
        for char in line:
            score *= 5
            if char == "(":
                score += 1
            elif char == "[":
                score += 2
            elif char == "{":
                score += 3
            elif char == "<":
                score += 4
        scores.append(score)
    
    scores.sort()
    print(scores[len(scores)//2])