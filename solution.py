# Link nearby observations and count only big connected groups
import sys
import numpy as np

EPS_FACTOR = 2.6  # eps = EPS_FACTOR * median nearest-neighbor distance
MIN_SIZE = 5  # Smaller groups are treated as noise


def count_planets(points):
    n = len(points)
    if n == 0:
        return 0

    def dist_from(i):
        # Build an array of distances from each point to all points
        return np.sqrt(((points - points[i]) ** 2).sum(axis=1))

    # Typical spacing between nearest-neighbors
    nearest = np.zeros(n)
    for i in range(n):  # n * O(n)
        d = dist_from(i)  
        d[i] = np.inf
        nearest[i] = d.min()
    eps = EPS_FACTOR * np.median(nearest)

    # Flood fill (iterative DFS O(n ** 2))
    visited = np.zeros(n, dtype=bool)
    n_planets = 0
    for point in range(n):  # For loop performs n * O(1) checks
        if visited[point]:
            continue
        visited[point] = True
        stack, size = [point], 1
        while stack:  # While loop executes a total of n times
            i = stack.pop()
            near = np.where((dist_from(i) <= eps) & (visited == False))[0]  # O(n)
            visited[near] = True
            stack.extend(near.tolist())
            size += len(near)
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
