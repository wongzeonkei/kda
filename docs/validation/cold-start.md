# Diagnose a cold-start timeout

Record the suite command, wall-time limit, last completed case, process state and log timestamps. A timeout is a censored observation. The elapsed time at termination is only a lower bound on completion time.

1. Reproduce in a new process with an independent empty compiler cache. Record other active caches, including persistent tuning or framework caches. Preserve existing caches.
2. Compare the same suite with populated caches as a diagnostic. Separate collection, reference computation, compilation, tuning, first load, steady execution and result export using timestamps or a small targeted trace.
3. If trial compilation dominates, [inspect the candidate search](../optimization/autotune.md). If both runs stall on the same case, check the reference, launch errors, synchronization and progress of that case.
4. Use subsets to locate the blocker. Keep the original case matrix and wall-time gate for acceptance. When cold validation is required, run the entire correctness suite and benchmark separately with their own fresh cache directories.

Report per-suite elapsed time, cache scope, exit status, passed, skipped and missing cases. Keep warm latency in a separate column. A warm pass can establish correctness while cold completion remains unresolved.
