from time import sleep
F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day5/1/"

file = F_INPUT

def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

input = get_input()
items = input[input.index('\n') + 1:]
ranges = input[:input.index('\n')]

fresh = 0

for item in items:
    rangesAvailable = 0
    for limit in ranges:
        current_limit = range(int(limit.split('-')[0]), int(limit.split('-')[1]) + 1)
        if int(item) in current_limit:
            rangesAvailable += 1
    if rangesAvailable >= 1: fresh += 1

print(fresh)