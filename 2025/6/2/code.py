from math import prod
import re

F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day6/2/"

file = F_INPUT

def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

def operator_split(data, oplist):
    finish = []
    offset = 0
    for each in re.findall(r"([*|+]\s+)", oplist):
        finish.append(data[offset:offset + len(each) - 1])
        offset += len(each)
    return finish

inputs = get_input()
oplist = inputs[-1]

inputs = [operator_split(x.replace('\n', ''), oplist) for x in inputs[:-1]]
total = 0

transposed = [list(row) for row in zip(*inputs)] 

for index, operation in enumerate(transposed):
    operations = [int(''.join(x)) for x in list(zip(*operation))]
    if oplist.split()[index] == "+":
        total += sum(operations)
    elif oplist.split()[index] == "*":
        total += prod(operations)

print()
print(total)