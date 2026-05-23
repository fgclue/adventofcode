from re import fullmatch, sub

F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day3/1/"

file = F_INPUT

def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

input = get_input()
def best_subsequence_12(bank):
    k = 12
    result = []
    start = 0
    n = len(bank)

    while len(result) < k:
        # Remaining positions needed
        remaining = k - len(result)

        # Range we can search: from start to (n - remaining)
        end = n - remaining

        # Choose the maximum digit in bank[start : end+1]
        window = bank[start:end+1]
        best_digit = max(window)
        best_index = window.index(best_digit) + start

        result.append(best_digit)
        start = best_index + 1

    return int("".join(result))


total = 0

for line in input:
    line = line.strip()
    digits = list(line)
    joltage = best_subsequence_12(digits)
    print(joltage)
    total += joltage

print()
print(total)
