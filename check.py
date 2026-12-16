
import subprocess
import sys
import time
import statistics

RUNS = 1000


def run(file):
    start = time.perf_counter()
    p = subprocess.run(
        [sys.executable, file],
        capture_output=True,
        text=True,
        timeout=30
    )
    elapsed = time.perf_counter() - start
    return p, elapsed

original_times = []
golfed_times = []
match = True

for i in range(RUNS):
    # Alternate execution order
    files = ["life_readable.py", "life_golfed.py"]
    if i % 2:
        files.reverse()

    results = {}
    for file in files:
        p, t = run(file)
        results[file] = (p, t)

    original, t1 = results["life_readable.py"]
    golfed, t2 = results["life_golfed.py"]

    original_times.append(t1)
    golfed_times.append(t2)

    if original.stdout != golfed.stdout or original.returncode != golfed.returncode:
        match = False
        print(f"Mismatch on run {i+1}")

a = statistics.median(original_times)
b = statistics.median(golfed_times)

print(f"\nRuns: {RUNS}")
print("OUTPUT:", "ALL MATCH" if match else "MISMATCH")
print(f"Original median: {a:.6f}s")
print(f"Golfed median:   {b:.6f}s")
print(f"Speedup:         {a/b:.3f}x")
print(f"Time saved:      {(a-b)*1000:.3f} ms per run")
