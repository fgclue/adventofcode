def get_input(file: str = './input.txt'):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

class WraparoundInt():
    def __init__(self, number: int, min: int, max: int):
        self.number: int = int(number)
        self.min: int = int(min)
        self.max: int = int(max)
    
    def add(self, addend: int):
        original = int(self.number)
        self.number += int(addend)
        if self.number > self.max:
            self.number = (original + addend - self.max - 1) # (number + add - max - one)
            self.add(0)

    def subtract(self, subthratend: int):
        original = int(self.number) # 68
        self.number -= int(subthratend) # 99 - (82 - 14 - 1)
        if self.number < self.min:
            self.number = self.max - (subthratend - original - 1) # (max - (sub - number - one))
            self.subtract(0)

    def __str__(self):
        return str(self.number)

input = get_input()
number = WraparoundInt(50, 0, 99)

zeros = 0

for command in input:
    direction = command[0]
    amount = int(command[1:])
    print(number, direction, amount)
    if direction == "L":
        number.subtract(amount)
    else:
        number.add(amount)
    if int(str(number)) == 0: zeros += 1

print()
print(zeros)