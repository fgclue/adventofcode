F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day1/2/"

file = F_INPUT

def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

number = 50
zeros = 0

for line in get_input():
    direction = line[0]
    amount = int(line[1:])
    
    step = -1 if direction == "L" else 1

    for _ in range(amount):
        number = (number + step) % 100
        if number == 0:
            zeros += 1
    

    print(number, direction, amount, ">", zeros)

print()
print(zeros)