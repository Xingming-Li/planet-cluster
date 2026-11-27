# In O((k1 + k2) * n) expected time
import sys
from itertools import product
import numpy as np

SEED = 42
N_SAMPLE = 1000  # Constant number of points sampled to estimate median nearest-neighbor distance
EPS_FACTOR = 2.6  # eps = EPS_FACTOR * median nearest-neighbor distance
MIN_SIZE = 5  # Smaller groups are treated as noise
OFFSETS = list(product((-1, 0, 1), repeat=3))  # 27 cell offsets (constant)


def count_planets(points):
    n = len(points)
    if n == 0:
        return 0

    def dist_from(i):
        # Build an array of distances from each point to all points
        return np.sqrt(((points - points[i]) ** 2).sum(axis=1))

    # Median nearest-neighbor distance is estimated from a fixed-size (k1) random sample of points
    # Each compared against all n points: O(k1 * n)
    rng = np.random.default_rng(SEED)
    idx = rng.choice(n, size=min(n, N_SAMPLE), replace=False)
    nearest = np.zeros(len(idx))
    for k, i in enumerate(idx):  # At most k1 iterations * O(n)
        d = dist_from(i)  
        d[i] = np.inf
        nearest[k] = d.min()
    eps = EPS_FACTOR * np.median(nearest)
    eps_sqd = eps ** 2

    # Build a grid: time O(n), space O(n)
    cell = np.floor(points / eps).astype(np.int64)
    cell = list(map(tuple, cell.tolist()))
    grid = {}
    for i, c in enumerate(cell):
        grid.setdefault(c, []).append(i)

    # Flood fill (iterative DFS O(k2 * n): n pops, each scanning k2 points in 27 cells)
    visited = np.zeros(n, dtype=bool)
    n_planets = 0
    for point in range(n):  # For loop performs n * O(1) checks
        if visited[point]:
            continue
        visited[point] = True
        stack, size = [point], 1
        while stack:  # While loop executes a total of n times
            i = stack.pop()
            cx, cy, cz = cell[i]
            x, y, z = points[i]
            for dx, dy, dz in OFFSETS:  # 27 cells: constant
                for j in grid.get((cx + dx, cy + dy, cz + dz), []):
                    if visited[j]:
                        continue
                    xj, yj, zj = points[j]
                    if (x - xj) ** 2 + (y - yj) ** 2 + (z - zj) ** 2 <= eps_sqd:
                        visited[j] = True
                        stack.append(j)
                        size += 1
        if size >= MIN_SIZE:
            n_planets += 1
    return n_planets


def main():
    lines = sys.stdin.read().strip().splitlines()[1:]  # Skip header
    rows = [l.split(",")[:3] for l in lines if l.strip()]  # x, y, z only
    points = np.array(rows, dtype=float)
    print(count_planets(points))


if __name__ == "__main__":
    main()
