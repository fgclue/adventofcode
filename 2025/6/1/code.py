import re
from math import prod

F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day6/1/"

file = F_INPUT

def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

input = list(zip(*[x.split() for x in get_input()]))
total = 0

for operation in input:
    print(operation[:-1])
    if operation[-1] == "+":
        total += sum([int(x) for x in operation[:-1]])
    elif operation[-1] == "*":
        total += prod([int(x) for x in operation[:-1]])

print()
print(total)