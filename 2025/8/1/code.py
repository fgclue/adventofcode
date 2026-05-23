from math import sqrt

F_INPUT = "input.txt"
F_TEST = "test.txt"
F_TEST2 = "test2.txt"

DBG_PREFIX = "./day8/1/"

file = F_TEST
# Minimum Spanning Tree problem, solved using Kruskal's algorithm and Union-Find
def get_input(file: str = file):
    with open(file, 'r') as input:
        lines = input.readlines()
    return lines

raw_data = ''.join(get_input())

LIMIT = 1000 

# ---------------------------------------------------------
# 3. PARSE DATA
# ---------------------------------------------------------
points = []
for line in raw_data.strip().split('\n'):
    # Remove whitespace and split by comma
    parts = line.strip().split(',')
    # Convert to integers and add to list
    points.append([int(x) for x in parts])

print(f"Loaded {len(points)} points.")

# ---------------------------------------------------------
# 4. KRUSKAL LOGIC
# ---------------------------------------------------------
parent = {}
group_size = {}

def makeset(n):
    for i in range(n):
        parent[i] = i
        group_size[i] = 1

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

def union(x, y):
    root_x = find(x)
    root_y = find(y)
    if root_x != root_y:
        # Merge smaller into larger (optional optimization) but basic merge works
        parent[root_x] = root_y
        group_size[root_y] += group_size[root_x]
        group_size[root_x] = 0

# A. Generate Edges
edges = []
num_points = len(points)

print("Calculating distances...")
for i in range(num_points):
    for j in range(i + 1, num_points):
        p1 = points[i]
        p2 = points[j]
        dist = sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2 + (p1[2]-p2[2])**2)
        edges.append((i, j, dist))

# B. Sort edges
print("Sorting edges...")
edges.sort(key=lambda x: x[2])

# C. Process Edges
makeset(num_points)

print(f"Connecting the {LIMIT} closest pairs...")
# Ensure we don't crash if LIMIT > total edges
count_to_process = min(len(edges), LIMIT)

for i in range(count_to_process):
    u, v, w = edges[i]
    union(u, v)

# D. Calculate Results
final_sizes = []
for i in range(num_points):
    if parent[i] == i: # Only count roots
        final_sizes.append(group_size[i])

final_sizes.sort(reverse=True)
top_3 = final_sizes[:3]

print(f"Top circuit sizes: {top_3}")

if len(top_3) >= 3:
    print(f"Final Answer: {top_3[0] * top_3[1] * top_3[2]}")
else:
    print("Not enough circuits formed (need at least 3).")
    if len(top_3) > 0:
        print(f"Current Max Size: {top_3[0]}")