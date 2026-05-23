from re import fullmatch, sub

F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day2/1/"

file = F_INPUT

def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

input = ''.join(get_input()).replace('\n', '').split(',')
errors = 0
total = 0
errnumbers = [] #type:ignore

for line in input:
    start = int(line.split('-')[0])
    end = int(line.split('-')[1])
    
    for number in range(start, end + 1):
        #print(number)
        if (True if fullmatch(r"\b(\d+)\1{1,}\b", str(number)) else False):
            errors += 1
            total += number
            errnumbers = errnumbers + [number]

    #print(start, end)

print()
print(input)
print(True if fullmatch(r"\b(\d+)\1{1,}\b", str(1212)) else False)
print(errors)
print(errnumbers)
print()
print(total)