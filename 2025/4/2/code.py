from re import fullmatch, sub
from pprint import pprint

F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day4/2/"

file = F_INPUT

def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

#    -1 00 +1

# -1 OK OK @@

# 00 OK OK OK

# +1 OK OK OK

def get_adjacent_rolls_of_paper(diagram, x, y, true="@"):
    height = len(diagram)
    width = len(diagram[0])

    directions = [
        (-1,-1), (-1,0), (-1,1),
        ( 0,-1),         ( 0,1),
        ( 1,-1), ( 1,0), ( 1,1)
    ]

    count = 0
    for dy, dx in directions:
        ny, nx = y + dy, x + dx
        if 0 <= ny < height and 0 <= nx < width:
            if diagram[ny][nx] == true:
                count += 1

    return count


print(get_adjacent_rolls_of_paper(
    [
        [".", "@"],
        ["@", "@"]
    ],
    x = 0,
    y = 0
))

input_data = [list(line.strip()) for line in get_input()]
adjacentSquares = 0

roll_number = 1
twns = 0

while roll_number != 0:
    for y, row in enumerate(input_data):
        for x, cell in enumerate(row):
            if cell != "@":
                continue
            adj = get_adjacent_rolls_of_paper(input_data, x, y)

            if adj < 4:
                adjacentSquares += 1
                input_data[y][x] = "."
            
            roll_number = adjacentSquares
            print(roll_number)

print(adjacentSquares)