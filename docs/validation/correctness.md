# Validate dispatch and ownership

Freeze the public reference, input generator and tolerances. Record the actual function and kernel on both sides of each new guard. A correct fallback result alone can hide an unused specialization.

| Change | Small discriminating checks |
| --- | --- |
| Inference bypass or intermediate reuse | Gradients enabled and disabled, each differentiable input in turn, and any required saved state or gradient outputs |
| Packed offsets or masked tiles | Mixed lengths, shortest legal row, partial tail, empty visible region and first shape beyond the guard |
| Changed layout or dispatch | Supported strided inputs, alignment boundary, device and current stream, output shape, stride and aliasing |
| Cached metadata or scratch buffers | Hold an old output across calls, change data at fixed shape, change shape, repeat on independent streams where supported |
| Split or fused reduction | Extreme finite scores, ties, masks, accumulation precision and state handoff |

Use the supported subset for the change. Keep supplemental checks separate from the official suite. On a mismatch, save the smallest reproducer and the first divergent intermediate where practical. Stop benchmarking a known-invalid candidate and restore the accepted version.
