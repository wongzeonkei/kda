# Remove a host dependency

A scalar read can block the host until earlier device work completes. Trace the value from its producer to the next allocation, branch or grid calculation. A long wait at a read may include earlier kernel execution. Check a timeline or isolate the dependency before attributing the whole delay to the read.

1. Identify the actual count and a proven upper bound available on the host. Distinguish the per-sequence launch bound from total capacity across a packed batch.
2. Check the worst legal offset, index width and temporary memory cost. If the bound is loose or the public result must have an exact shape, keep a safe fallback.
3. Allocate bounded scratch space and compute counts and exclusive offsets on the device. Use the real per-sequence counts to guard reads, writes and reductions. Ensure empty segments have the defined output.
4. Keep offsets and scratch space valid on the current stream. A reused allocation must preserve outstanding consumers and independent outputs.

Compare complete calls with mixed lengths, a tail shorter than one window, maximum capacity and consecutive calls with different data. Record extra launches, idle programs and peak memory. Accept only if the removed wait outweighs the added work under the task metric.
