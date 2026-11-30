import sys
import numpy as np

lines = sys.stdin.read().strip().splitlines()[1:]
times = [l.split(",")[3] for l in lines if l.strip()]
times = np.array(times, dtype=float)

time_sort = times[np.argsort(times)]
time_diff = np.diff(time_sort)

print("Mean interval:", np.mean(time_diff))
print("Std interval:", np.std(time_diff))
print("Min interval:", np.min(time_diff))
print("Max interval:", np.max(time_diff))