# Decide between a smaller pool and early pruning

Inspect the Hygon backend's actual configuration loader and any runtime overrides. For every kernel, record which table it consumes, the padded head dimension, which configurations survive filtering and the measured winner. Count shared tables once when reporting edits. Count actual searches separately for their callers.

In [Parallax](cases/parallel-parallax.md), grouped and ungrouped dK/dV shared candidates. A change motivated by grouped inputs also reduced the options for ungrouped ones. Packed inputs relied on a matching KV and query tile. Preserve a legal fallback for every family before measuring a smaller pool.

- Prefer editing the candidate table when representative winners overlap and the reduced pool meets the cold budget.
- Consider early pruning when legal or competitive tiles depend strongly on dtype, grouping, length or resources. Test immediately around the thresholds and on unseen workloads.
- Compare fixed launch rules if the input family is stable and search cost still dominates. Preserve the original comparison route and test changes in compiler version.

Separate cold wall time from steady API latency. A faster cold run can select a weaker tile. A warm gain on a path bypassing the tuner cannot establish a better search policy.
