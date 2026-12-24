---
name: hygon-optimization
description: Diagnose and optimize GPU operators on Hygon DCUs, including BW1000 Triton and FlagTree kernels. Use for Hygon launch failures, cold-start and autotuning costs, timing differences, or low utilization. Includes measured attention examples.
---

# Hygon operator optimization

Confirm the target backend and imported operator first. Use the task's assigned device, measurement scope, reference and permissions. Keep experiments and raw logs in the task workspace.

1. Identify the first failing gate or the strongest measured bottleneck. If device identity or a resource limit is uncertain, consult [hardware checks](references/hardware.md). For a toolchain change, consult [compiler checks](references/triton.md).
2. Match the symptom in the [Hygon index](references/INDEX.md). Read only the relevant note or case. Use a case when it helps decide between alternatives. Check the current shape family, dispatch, mode and SDK before reusing a configuration.
3. Predict an observable change, choose one control and test the full call. Distinguish correctness, suite time, steady latency, target scores and relative speedups. Record failures and retain the last accepted implementation.

For code review or planning, separate historical evidence from actions still needed. A matching case does not authorize device work or establish current performance.
