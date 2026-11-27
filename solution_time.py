# Count planets using space and time
import sys
import numpy as np

EPS_FACTOR = 2.6  # eps = EPS_FACTOR * median nearest-neighbor distance
MIN_SIZE = 5  # Smaller groups are treated as noise


def pairwise_dist(points):
    # Calculate distances between all pairs of point, and return an n * n matrix: Time - O(n ** 2), Space - O(d * n ** 2)
    return np.sqrt(((points[:, None, :] - points[None, :, :]) ** 2).sum(axis=2))


def count_planets(points):
    n = len(points)
    if n == 0:
        return 0
    space, t = points[:, :3], points[:, 3]

    # Typical speed: spatial nearest neighbor's distance / time difference
    d = pairwise_dist(space)
    np.fill_diagonal(d, np.inf)
    nearest = d.argmin(axis=1)
    dt = np.maximum(np.abs(t - t[nearest]), 1e-9)  # Time difference between each point and its nearest neighbor
    speed = np.median(d.min(axis=1) / dt)
    
    # Time rescaled into space units
    pts = np.column_stack([space, speed * t])
    d = pairwise_dist(pts)  # Four-dimensional distance matrix
    np.fill_diagonal(d, np.inf)
    eps = EPS_FACTOR * np.median(d.min(axis=1))
    np.fill_diagonal(d, 0.0)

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
            near = np.where((d[i] <= eps) & (visited == False))[0]  # O(n)
            visited[near] = True
            stack.extend(near.tolist())
            size += len(near)
        if size >= MIN_SIZE:
            n_planets += 1
    return n_planets


def main():
    lines = sys.stdin.read().strip().splitlines()[1:]
    rows = [l.split(",") for l in lines if l.strip()]
    points = np.array(rows, dtype=float)
    print(count_planets(points))


if __name__ == "__main__":
    main()
