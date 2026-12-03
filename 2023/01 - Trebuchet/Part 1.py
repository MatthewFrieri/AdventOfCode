data = open('Data.txt', 'r')

total = 0

for line in data:
    calibration = ''
    last_digit = ''

    for ch in line.strip():
        if calibration == '' and ch.isdigit():
            calibration += ch
        
        if ch.isdigit():
            last_digit = ch


    calibration += last_digit
    total += int(calibration)

print(total)