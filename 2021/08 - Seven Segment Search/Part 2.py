with open("Data.txt") as file:
    data = file.readlines()
    outputs = []

    # Set up lists
    for i, line in enumerate(data):
        data[i] = line.split(" ")
        data[i][-1] = data[i][-1].strip()
        outputs.append(data[i][11:])
        del data[i][10:]

    total = 0
    for i, line in enumerate(data):
        one = ""
        four = ""
        seven = ""
        eight = ""
        A = ""
        B = ""
        C = ""
        D = ""
        E = ""
        F = ""
        G = ""
        CF = ""
        EG = ""
        BD = ""

        for digit in line:
            if len(digit) == 2:
                one = digit
            elif len(digit) == 3:
                seven = digit
            elif len(digit) == 4:
                four = digit
            elif len(digit) == 7:
                eight = digit
        
        # Find segments
        for letter in seven:
            if letter not in one:
                A = letter
            else:
                CF += letter
        for letter in four:
            if letter not in one:
                BD += letter
        for letter in eight:
            if letter not in seven and letter not in four:
                EG += letter

        for digit in line:
            # The digit is a 3
            if len(digit) == 5 and seven[0] in digit and seven[1] in digit and seven[2] in digit:
                for letter in digit:
                    if letter not in seven:
                        if letter in BD:
                            D = letter
                        elif letter in EG:
                            G = letter
        
        for letter in BD:
            if letter not in D:
                B = letter
        for letter in EG:
            if letter not in G:
                E = letter

        for digit in line:
            # The digit is a 2
            if len(digit) == 5 and E in digit:
                for letter in digit:
                    if letter in one:
                        C = letter
        
        for letter in CF:
            if letter not in C:
                F = letter
       

        # Find answer
        line = outputs[i]

        num = ""
        for digit in line:
            if len(digit) == 2:
                num += "1"
            elif len(digit) == 3:
                num += "7"
            elif len(digit) == 4:
                num += "4"
            elif len(digit) == 7:
                num += "8"
            elif len(digit) == 6:
                if D not in digit:
                    num += "0"
                elif E in digit:
                    num += "6"
                elif C in digit:
                    num += "9"
            elif len(digit) == 5:
                if C in digit and F in digit:
                    num += "3"
                elif C in digit and E in digit:
                    num += "2"
                elif F in digit and B in digit:
                    num += "5"
        total += int(num)

    print("Total of all displays is", total)