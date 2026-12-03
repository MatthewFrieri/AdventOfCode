with open("Data.txt") as file:
    lines = file.readlines()
    for i, line in enumerate(lines): lines[i] = line.strip()

    polymer = list(lines[0])
    rules = lines[2:]
    for i, line in enumerate(rules): rules[i] = line.split(" -> ")

    elements = {}
    for rule in rules:
        elements.setdefault(rule[1], 0)

    for step in range(40):
        print(step)
        insertions = []
        for i in range(len(polymer)-1):
            pair = "".join(polymer[0+i:2+i])
            for rule in rules:
                if pair in rule:
                    insertions.append(rule[1])
        
        for i, letter in enumerate(insertions):
            polymer.insert(i*2 + 1, letter)
       
    
    for key in elements.keys():
        elements[key] = polymer.count(key)
    
    print(f"Difference = ", max(elements.values()) - min(elements.values()))

    # SOOOO SLOWWWWW