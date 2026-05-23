F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day5/2/"

file = F_INPUT

def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

input = get_input()
ranges = input[:input.index('\n')]
sorted_ranges = []

for limit in ranges:
    formatted_range = limit.replace('\n', '').split('-')
    start = int(formatted_range[0])
    end = int(formatted_range[1])

    sorted_ranges += [[start, end]]

sorted_ranges = sorted(sorted_ranges)

merged = [] # type: ignore

for limit in sorted_ranges:
    start = limit[0]
    end = limit[1]

    if len(merged) == 0: 
        merged = merged + [[start, end]]
        continue

    if start > merged[-1][1]:
        merged = merged + [[start, end]]
        continue

    E = merged[-1][0]
    F = max(merged[-1][1], end)

    merged[-1] = [E, F]

print(merged)

fresh = 0

for limit in merged:
    fresh += limit[1] - limit[0] + 1

print()
print(fresh)