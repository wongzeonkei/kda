# Compare timers and audit coverage

## Establish the boundary

Follow the benchmark closure to the imported implementation. Record which timer branch executes, synchronization, preparation, output allocation, warmup, repetition units and statistic. Include required quantization, preprocessing, state updates and output conversion inside the designated boundary.

A batch of device events can capture gaps between submissions. A timing helper may also use events, with different batching and warmup. Graph replay can remove repeated host work. For replay, report capture policy, calls per replay, buffer ownership and the divisor used to convert elapsed time to one invocation.

Compare implementations with the same timer and setup. If a timer changes, rerun the original implementation with the new timer as a control. Show any older measurement separately. A smaller value from a different timer alone cannot establish an implementation speedup.

## Match before scoring

Join on operator, phase, dtype, full shape and semantic options such as mask, grouping, layout or cache mode. Check units and reject duplicates, errors, non-finite or non-positive latencies. Keep every required case visible. Missing data leaves a required aggregate incomplete.

For an equal-weight target-over-latency contract, compute each target divided by its measured latency and average the unrounded ratios. Separately report before divided by after, per-family scores, pass counts and regressions. Use the specified statistic across repeated runs before aggregating cases. Avoid applying a target adjustment twice.

For example, targets of 2 and 4 ms with measured times of 1 and 5 ms give ratios of 2 and 0.8. Their mean is 1.4, with one of two cases inside its limit. A mean threshold and an all-cases gate answer different questions. Follow the task's declared rule.
