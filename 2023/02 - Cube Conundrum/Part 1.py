data = open('Data.txt', 'r').readlines()

LIMITS = {'red': 12,
          'green': 13,
          'blue': 14}

total = 0

for line in data:
    id = int(data.index(line))+1

    line = line.strip()
    broken = line.split(':')
    valid_game = True

    game = broken[1].split(';')
    #print('\n'+line)
    
    for draw in game:
        draw = draw.strip()

        for pair in draw.split(', '):

            token = pair.split()
            #print(token)
            
            count = int(token[0])
            color = token[1]

            if count > LIMITS[color]:
                valid_game = False

    if valid_game:
        #print("valid game", id)
        total += id

print(total)