import time
import random

# Function that keeps the CPU busy with a task in order to simulate stress on the machine
# Let's put actual workload, such as estimating pi with a Monte Carlo simulation
def burn(seconds):

    # End after a number of seconds
    t_end = time.monotonic() + seconds
    n = 0
    k = 0
    # We generate random points between 0 and 1 for the given number of seconds
    while time.monotonic() < t_end:
        x = random.random() 
        y = random.random()
        n = n + 1
        if x**2 + y**2 <= 1:
            k = k + 1

    # Return the value of pi and the number of iterations
    return 4 * k / n, n

def main():
    pi, n = burn(120)
    print(pi)
    print(n)

if __name__ == "__main__":
    main()

