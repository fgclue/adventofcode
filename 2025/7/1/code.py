import sys
from functools import lru_cache

sys.setrecursionlimit(5000)

F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day7/1/"

file = F_INPUT
visualization = True

def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

grid = [row for row in ''.join(get_input()).split('\n') if len(row) > 0]

@lru_cache
def solve_beam_splits():
    height = len(grid)
    width = len(grid[0])
    
    # 2. Find Start Column
    # The beam starts at S in the first row
    try:
        start_col = grid[0].index('S')
    except ValueError:
        print("Start 'S' not found.")
        return

    # 3. Initialize Simulation
    # active_cols holds the column indices where a beam exists in the current row
    active_cols = {start_col}
    total_splits = 0

    # 4. Process Row by Row
    for r in range(height):
        next_active_cols = set()
        
        # Check every column that currently has a beam
        for c in active_cols:
            # Bounds check (just in case)
            if c < 0 or c >= width:
                continue
            
            char = grid[r][c]
            
            if char == '^':
                # It's a splitter!
                total_splits += 1
                # Splits create two beams in the NEXT row
                # The visual pattern implies the beam shifts Left and Right
                next_active_cols.add(c - 1)
                next_active_cols.add(c + 1)
                
            elif char == '.' or char == 'S':
                # Pass through
                # Passes strictly vertical to the next row
                next_active_cols.add(c)
        
        # Move to the next row
        active_cols = next_active_cols
        
        # If no beams left (e.g., they all went out of bounds), stop
        if not active_cols:
            break

    print(f"Total splits: {total_splits}")

solve_beam_splits()