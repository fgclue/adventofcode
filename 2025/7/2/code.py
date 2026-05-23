import sys
from functools import lru_cache
from collections import defaultdict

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
def solve_timelines():
    height = len(grid)
    width = len(grid[0])
    
    # Find Start Column
    try:
        start_col = grid[0].index('S')
    except ValueError:
        print("Start 'S' not found.")
        return

    # Initialize Simulation
    # instead of a set {col}, we use a dict {col: count_of_timelines}
    # We start with 1 timeline at the start column
    active_timelines = defaultdict(int)
    active_timelines[start_col] = 1

    # Process Row by Row
    for r in range(height):
        next_active_timelines = defaultdict(int)
        
        # Iterate through all columns that currently have active timelines
        for c, count in active_timelines.items():
            
            # 1. Check Bounds (Beams that flew off the map die)
            if c < 0 or c >= width:
                continue
            
            char = grid[r][c]
            
            if char == '^':
                # SPLITTER
                # The 'count' timelines here split into two new directions.
                # If we had 5 timelines reaching here, we now have 5 going left
                # and 5 going right.
                next_active_timelines[c - 1] += count
                next_active_timelines[c + 1] += count
                
            elif char == '.' or char == 'S':
                # PASS THROUGH
                # The timelines continue straight down
                next_active_timelines[c] += count
            
            # Note: If char is anything else (like a wall '#'), 
            # the timelines stop here (we don't add to next_active_timelines)

        # Move to the next row
        active_timelines = next_active_timelines
        
        # Optimization: If no beams left, stop early
        if not active_timelines:
            break

    # The result is the sum of all timeline counts existing after the last row
    total_timelines = sum(active_timelines.values())
    print(f"Total timelines created: {total_timelines}")


solve_timelines()