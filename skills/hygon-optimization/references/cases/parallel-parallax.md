# Parallel Parallax on BW1000

Use this case to separate cold compilation, timing changes and steady Prefill latency. Source: [FlagAttention PR 270](https://github.com/flagos-ai/FlagAttention/pull/270), [final revision](https://github.com/flagos-ai/FlagAttention/commit/949b3dfbdbec1334aab07f08d06b6d46b379ad13).

## One timeout, several possible interventions

A run with the full search restored timed out during correctness at 900.27 s. Its separate benchmark completed in 397.06 s. Backward specializations contributed searches that the inference benchmark did not exercise.

| Historical experiment | Cold correctness | Cold benchmark | Decision |
| --- | ---: | ---: | --- |
| Python launch rules without online tuning | 334.95 s | 104.55 s | Fast startup, but maintained a separate configuration policy |
| Dynamic early pruning | 405.54 s | 115.21 s | Smaller searches, with five additional pruning helpers |
| Reduced YAML pool during policy comparison | 597.57 s | 165.94 s | Met both limits with the existing pruning rules |
| Final revision with the reduced pool | 594.77 s | 166.84 s | 44/44 tests and 18/18 benchmark cases completed |

These were separate runs. Other implementation changes occurred between revisions. The selection favored maintainability within a 900 s per-suite budget. Seven of eight tuned forward workloads chose the same configuration in the dynamic and reduced-pool comparison. Much of the score difference came from short paths bypassing that tuner.

## What survived review

- Retain six autotuners and their filtering logic. The forward table went from 60 to 45 entries, fused dQ/dR from 64 to 51, and shared dK/dV from 64 to 56. This removed 36 entries across three pools. Preserve the matching tiles used by variable-length calls and check both dK/dV consumers.
- Save backward intermediates only when gradient tracking is enabled and any of Q, R, K or V requires gradients. The two paths share forward math.
- For eligible dense BF16 inference, shrink query tiles for very short sequences and for padded head dimensions. At D=100 and T=111, 32-row tiles increased the number of query blocks from two to four. The full call went from 0.039360 to 0.023360 ms.
- Put longer causal scans at lower grid indices when enough independent work exists. With 64-row tiles, B=2, HQ=8 and T=512 yield 128 programs. B=2, HQ=2 and T=1024 yield only 64. On the 80-CU device the shorter sequence qualified for reverse mapping while the longer one did not.

## Keep timing and implementation effects separate

The testing helper enabled Triton `do_bench` on Hygon for Prefill. The comparison used the original operator from `7a41091` with the same timer as the optimized version. Earlier Prefill event measurements were excluded. Decode used graph replay in both runs and its implementation was unchanged.

| Historical BF16 workload | Mean before / after | Mean target / latency | Within target |
| --- | ---: | ---: | ---: |
| Prefill | 1.2051× | 1.1967× | 7/14 |
| Decode | 1.0124× | 8.5990× | 4/4 |
| All | 1.1623× | 2.8417× | 11/18 |

Nine Prefill cases improved, one tied and four regressed. Decode dominates the aggregate target score. Use the Prefill before/after ratio to assess the implementation change. Small fluctuations on unchanged Decode do not establish a new optimization.

## Test the hypothesis again

Start correctness and benchmark in separate processes with independent empty Triton caches. Record wall time, the actual selected configurations and full-call medians. Hold the timer fixed. Test grouped and ungrouped heads, variable lengths, windowed inference, gradients and neighboring tile boundaries. Revisit the policy if the deadline, coverage or compiler changes.
