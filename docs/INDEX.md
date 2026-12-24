# Find an optimization method

Start with an observation from the current task. Follow one link, test its prediction and return here if the evidence changes. For a failing import or an incorrect initial result, start with [operator porting](operator-porting.md).

| Topic | Observation | Read |
| --- | --- | --- |
| cold-start | A fresh process stalls while a cached run finishes | [Isolate first-use costs](validation/cold-start.md) |
| autotune | First use repeatedly compiles and measures many variants | [Reduce search cost](optimization/autotune.md) |
| timing | Measurements change with the timer, replay or submission pattern | [Compare timers and coverage](validation/benchmarking.md) |
| coverage | A benchmark row is missing or an aggregate looks suspicious | [Audit keys and ratios](validation/benchmarking.md) |
| sync | Host reads of device lengths interrupt the next launch | [Remove a host dependency](optimization/host-device-sync.md) |
| parallelism | Too few programs run or the last few scans dominate | [Partition or reorder work](optimization/parallelism.md) |
| memory | Strided loads, repeated reads or layout copies dominate | [Trace data movement](optimization/memory-access.md) |
| fusion | Intermediate traffic is high or a fused kernel spills | [Choose a fusion boundary](optimization/kernel-fusion.md) |
| resources | Shared memory exceeds the launch limit or padding dominates | [Size tiles and stages](optimization/tiling-and-pipeline.md) |
| correctness | A fast path fails on an edge case, stream or repeated call | [Validate dispatch and ownership](validation/correctness.md) |

## Read on demand

For a Hygon DCU observation, the [Hygon index](../skills/hygon-optimization/references/INDEX.md) maps hardware questions and measured cases separately. Use `--backend hygon` to select it.

From the KDA checkout, use Python 3.9+ or follow the links above. The lookup command reads the chosen index. It opens a guide only with `--read`.

```sh
python scripts/kda_lookup.py
python scripts/kda_lookup.py autotune
python scripts/kda_lookup.py autotune --read
```

A backend can provide a separate table at `skills/<name>-optimization/references/INDEX.md`. Select that index explicitly with `--backend <name>`. If it is absent, use the common table and keep backend assumptions unverified.

## Curate lessons

Keep private paths, raw logs, evaluator inputs and temporary patches in the task workspace. A backend case can document a public revision, symptom, decision, rejected alternatives, measured outcome and limits. Promote a reusable decision rule here when its conditions and counterexamples are clear. Keep hardware constants in the case. Update an existing guide before creating a new one.

The lookup command recognizes three-column table rows with a lowercase topic, observation and one local Markdown link. Keep each topic unique within an index. Run `python -m pytest -q tests/test_kda_lookup.py` after changing the routes.
