from test_pi_with_monte_carlo import burn
import os
import csv
import time
from loky import ProcessPoolExecutor

def main():
    # We set the number of workers equal to our CPU count
    n_workers = os.cpu_count()
    with ProcessPoolExecutor(max_workers=n_workers) as executor:
        # Launch one CPU-bound job per core and keep the futures
        futures = []
        for i in range (n_workers):
            futures.append(executor.submit(burn, 120))

        # Sample the 1-minute load average every second while the jobs run
        start = time.monotonic()
        with open("loadavg.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["t", "load1"])
            for _ in range(130):
                time.sleep(1)
                writer.writerow([round(time.monotonic() - start, 2), os.getloadavg()[0]])

        # Collect the results (each burn returns (pi, n))
        for i, future in enumerate(futures):
            pi, n = future.result()
            print(f"worker {i}: pi = {pi} ({n} iterations)")

if __name__ == "__main__":
    main()
