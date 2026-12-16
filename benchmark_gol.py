from pathlib import Path
import statistics
import subprocess
import sys
import time

# Keep this file in the same folder as life_golfed.py and testing.py.
HERE = Path(__file__).resolve().parent
FILES = ("life_golfed.py", "life_readable.py")

SEED = 1          # Change this to test a different seed.
RUNS = 100      # Number of timed runs per program.


def run_once(filename):
    """Run one program with the chosen seed and return elapsed seconds."""
    start = time.perf_counter()
    result = subprocess.run(
        [sys.executable, str(HERE / filename)],
        input=f"{SEED}\n",
        text=True,
        capture_output=True,
        cwd=HERE,
        check=True,
    )
    elapsed = time.perf_counter() - start
    return elapsed


times = {filename: [] for filename in FILES}

print(f"Benchmarking each program {RUNS} times with seed {SEED}...")
print("Please avoid running other heavy tasks during the benchmark.\n")

# Alternate which program runs first to reduce order-related bias.
for i in range(RUNS):
    order = FILES if i % 2 == 0 else FILES[::-1]
    for filename in order:
        times[filename].append(run_once(filename))

averages = {
    filename: statistics.median(values)
    for filename, values in times.items()
}

print("Average execution time:")
for filename in FILES:
    print(f"  {filename}: {averages[filename] * 1000:.3f} ms")

original, experimental = FILES
difference = averages[original] - averages[experimental]

if difference > 0:
    print(f"\n{experimental} was faster by {difference * 1000:.3f} ms on average.")
elif difference < 0:
    print(f"\n{original} was faster by {-difference * 1000:.3f} ms on average.")
else:
    print("\nThe average times were equal.")

print("\nNote: timings include Python startup and output capture.")
