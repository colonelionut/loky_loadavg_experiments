# loky load average experiments

Experiments supporting my work on [joblib/loky#233](https://github.com/joblib/loky/issues/233)
(start workers depending on the system load average), done as an open-source
contribution for the Operating Systems course at UPB.
Implementation: [colonelionut/loky](https://github.com/colonelionut/loky) (branch `loadavg-max-load`).

![Load average vs. kernel model](loadavg_run2.png)

## Findings so far

- With 6 CPU-bound workers on 6 cores, `os.getloadavg()[0]` follows the kernel's
  exponential moving average (5 s updates, 60 s time constant) within ±0.003.
  After 2 minutes of full load it still reads only 5.3 out of 6.
- Inverting the filter from two consecutive readings recovers the instantaneous
  number of runnable processes with a 5 s delay instead of ~60 s.
- The load average only counts processes in its own kernel: with Windows apps
  running alongside WSL2, worker throughput dropped by 16% while the load
  average stayed the same.

## Files

- `test_pi_with_monte_carlo.py`: CPU-bound workload (Monte Carlo estimation of π)
- `observe_loadavg.py`: runs one worker per core with loky and logs the load average to CSV
- `plot_loadavg.py`: plots measured load, the EMA model and the reconstructed runnable count

More results as the implementation progresses.
