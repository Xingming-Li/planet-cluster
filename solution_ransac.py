#  Each planet's points lie near one plane (RANSAC): O(n_rounds * ITERS * n)
import sys
import numpy as np

SEED = 42
TOL = 0.6  # Point is on the plane if the distance is less than 0.6
MIN_SIZE = 5
ITERS = 2000  # Can be calculated by: T = log(1-p) / log(1-(1-e)^s)


def best_plane(points, rng):
    best = np.zeros(len(points), dtype=bool)
    for _ in range(ITERS):
        a, b, c = points[rng.choice(len(points), 3, replace=False)]  # Sample 3 points
        normal = np.cross(b - a, c - a)  # Cross product of vectors within the plane
        norm = np.linalg.norm(normal)
        if norm < 1e-9:  # Skip if three points are collinear
            continue
        inliers = np.abs((points - a) @ (normal / norm)) <= TOL
        if inliers.sum() > best.sum():
            best = inliers
    return best


def count_planets(points):
    rng = np.random.default_rng(SEED)
    pts, n_planets = points, 0
    while len(pts) >= MIN_SIZE:
        inliers = best_plane(pts, rng)
        if inliers.sum() < MIN_SIZE:
            break
        n_planets += 1
        pts = pts[inliers == False]
    return n_planets


def main():
    lines = sys.stdin.read().strip().splitlines()[1:]
    rows = [l.split(",")[:3] for l in lines if l.strip()]
    points = np.array(rows, dtype=float)
    print(count_planets(points))


if __name__ == "__main__":
    main()
