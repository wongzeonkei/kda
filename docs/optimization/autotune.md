# Reduce the cost of autotuning

Use this when a [cold run](../validation/cold-start.md) spends time comparing configurations. A launch configuration specifies how one kernel runs. Its cost depends on how often a new key triggers a search and which variants actually compile.

## Count the work

Group logs by kernel, effective tuning key, dtype and compile specialization. For each group capture the candidate pool, surviving configurations, trial times, selected configuration and first-call wall time. Include backward kernels when the test computes gradients. Check which cache survives a new process. Do not estimate compile time from the size of a configuration file alone.

## Choose a change

| Evidence | Candidate | Failure to check |
| --- | --- | --- |
| The same configurations lose across representative workloads | Remove consistently weak entries from the shared table | A rare dtype, packed layout or backward path loses its only legal tile |
| Winners vary with workload or a resource limit | Prune before benchmarking using properties available at launch | A threshold overfits measured shapes or leaves no legal candidate |
| Repeated searches correspond to equivalent work | Revisit the key and specialization boundaries | A shared choice becomes invalid for a different layout, mode or state output |
| One configuration is stable across a bounded family | Compare a guarded fixed launch against tuning | New shapes regress or a fallback silently changes precision |

Retain legal configurations for each caller of a shared table. Include near ties when rankings change across repeats. Choose the smallest set supported by coverage and measured trade-offs. There is no universal top-k cutoff.

## Decide

Hold the kernel body and timer fixed when comparing search strategies. Reset mutated state between trials. Test boundary shapes, a held-out shape, relevant training paths and fresh processes. Record selected configurations, cold suite duration and warm full-call ratios separately. Reject a reduction that breaks coverage or exceeds the task's regression budget.
