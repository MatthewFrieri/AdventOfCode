data = open('Data.txt', 'r').readlines()

total = 0

for line in data:

    min_values = {'red': 0,
                  'green': 0,
                  'blue': 0}


    line = line.strip()
    broken = line.split(':')

    game = broken[1].split(';')
    #print('\n'+line)
    
    for draw in game:
        draw = draw.strip()

        for pair in draw.split(', '):

            token = pair.split()
            #print(token)
            
            count = int(token[0])
            color = token[1]

            if min_values[color] < count:
                min_values[color] = count

    power = 1
    for n in min_values.values():
        power *= n
    total += power

print(total)