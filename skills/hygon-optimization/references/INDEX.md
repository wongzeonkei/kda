# Hygon reference index

Choose one row. For a general method, use the KDA common index when available. The case links below describe past BW1000 results. They are useful for generating hypotheses on a different device only after checking its constraints.

| Topic | Observation | Read |
| --- | --- | --- |
| hardware | The visible device, CU count or launch limit is unclear | [Verify the DCU](hardware.md) |
| compiler | The same source behaves differently across images | [Compare installed toolchains](triton.md) |
| profiling | A stage looks slow but attribution is uncertain | [Collect a discriminating trace](profiling.md) |
| timing | Event, Triton and replay numbers differ | [Audit the timing path](benchmarking.md) |
| cold-start | A full cold suite times out while warm runs pass | [Classify the timeout](troubleshooting.md) |
| resources | An LDS allocation prevents kernel launch | [Separate launch failures from runtime faults](troubleshooting.md) |
| autotune | Search cost is high across forward and backward variants | [Choose where to trim candidates](autotune.md) |
| fusion | A fused output has high register demand | [Chunk GLA](cases/chunk-gla.md) |
| sync | Device lengths block compression or block selection | [InfLLMv2](cases/infllmv2-attention.md) |
| parallelism | A short query leaves few independent KV scans | [InfLLMv2](cases/infllmv2-attention.md) |
| causal-tail | Long causal blocks leave a tail | [Parallel Parallax](cases/parallel-parallax.md) |
| chunk-gla | Compare chunk recurrence, state reads and gate preparation | [Chunk GLA](cases/chunk-gla.md) |
| infllmv2-attention | Compare sparse prefill, split decode and LDS fixes | [InfLLMv2](cases/infllmv2-attention.md) |
| parallel-parallax | Compare search policies, timing and query schedules | [Parallel Parallax](cases/parallel-parallax.md) |

**Reading scores.** In these records a target score averages target latency divided by measured latency over equally weighted cases. A before/after speedup uses measured baseline latency as the numerator. The historical workload, acceptance threshold and environment do not define the next task.
