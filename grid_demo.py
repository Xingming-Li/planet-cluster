# 2D demo of a spatial hash grid idea
import math

eps = 1.0
points = {
    "A": (0.2, 0.3), "B": (0.9, 0.5), "C": (1.6, 0.7),
    "D": (2.3, 1.1), "E": (5.2, 4.4), "F": (5.6, 4.9),
    "G": (3.1, 0.2), "H": (1.6, 2.8), "I": (1.9, 4.8),
}  # Coordinates: (x, y)

# Step 1: each point gets a cell (coordinates divided by eps, rounded down)
cell = {n: (math.floor(x / eps), math.floor(y / eps)) for n, (x, y) in points.items()}
grid = {}
for n, c in cell.items():
    grid.setdefault(c, []).append(n)
print("Step 1 - Which cell is each point in?")
for n, c in cell.items():
    print(f"  {n} at {points[n]} -> cell {c}")
print("\nGrid (cell -> points):", grid)

# Step 2: to find neighbors of a point, look only in its 3x3 block of cells
def neighbors(n):
    cx, cy = cell[n]
    x, y = points[n]
    checked, found = [], []
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for m in grid.get((cx + dx, cy + dy), []):
                if m == n:
                    continue
                checked.append(m)
                if math.dist((x, y), points[m]) <= eps:
                    found.append(m)
    return checked, found

print("\nStep 2 - Neighbors of each point")
n_points = len(points)
for n in points:
    checked, found = neighbors(n)
    print(f"  {n}: compared with {checked or 'nobody'} (instead of all {n_points-1} others) -> within eps: {found or 'none'}")

# Step 3: flood fill using those neighbor lists
seen, groups = set(), []
for n in points:
    if n in seen:
        continue
    seen.add(n)
    stack, group = [n], [n]
    while stack:
        i = stack.pop()
        for m in neighbors(i)[1]:
            if m not in seen:
                seen.add(m) 
                stack.append(m)
                group.append(m)
    groups.append(sorted(group))
print("\nStep 3 - connected groups:", groups)
