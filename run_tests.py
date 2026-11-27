# Run every solution on every tests/*.in and compare with tests/*.out.
# Usage: python run_tests.py [solution.py ...]   (default: all solutions)
import glob, subprocess, sys

sols = sys.argv[1:] or ["solution.py", "solution_ransac.py", "solution_gridhash.py", "solution_time.py"]
for sol in sols:
    print(sol)
    for inp in sorted(glob.glob("tests/*.in")):
        exp = open(inp[:-3] + ".out").read().strip()
        got = subprocess.run([sys.executable, sol], stdin=open(inp),
                             capture_output=True, text=True).stdout.strip()
        print(f"  {inp}: got {got}, expected {exp}  {'OK' if got == exp else 'FAIL'}")