data = open('Data.txt', 'r')
data = data.readlines()

total = 0

nums = {'one':'1',
        'two':'2',
        'three':'3',
        'four':'4',
        'five':'5',
        'six':'6',
        'seven':'7',
        'eight':'8',
        'nine':'9'
        }

def check_number(s):
    for num in nums:
        if s[:len(num)] == num:
            return num
    return ''


for line in data:
    #print('\n-------------LINE--------------', data.index(line)+1)
    line = line.strip()
    
    digits = []
    for i in range(len(line)):

        num = check_number(line[i:])
        if num:
            digits.append(nums[num])

        if line[i].isdigit():
            digits.append(line[i])

    #print(digits)
    #print(int(digits[0] + digits[-1]))
    total += int(digits[0] + digits[-1])

print(total)