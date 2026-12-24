# Choose the smallest useful device diagnostic

Use available tools in the assigned Hygon environment. Check the installed profiler and its support for this runtime before planning a trace. Do not assume a CUDA profiler works because the Python API uses the CUDA namespace.

| Question | Compare | Evidence that changes the next step |
| --- | --- | --- |
| Does a length read serialize the next launch? | The host call, device work and next submission on the same stream | A visible wait followed by dependent allocation supports trying device-side offsets |
| Does low parallelism matter? | Program count, workload per program and duration of the tail | An underfilled long scan supports a split experiment including its merge |
| Is a compiler change relevant? | The same specialization and tile on both stacks | A resource difference warrants a targeted code comparison |
| Does instrumentation disturb the symptom? | Uninstrumented full call before and after a short trace | If the slow mode disappears, leave the cause open |

Without a usable profiler, record the dispatch, launch metadata and a controlled full-call comparison. Label stage event measurements separately. Never infer a measured occupancy, bandwidth or spill count from elapsed time alone.
