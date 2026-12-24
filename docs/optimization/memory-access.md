# Check the cost of data movement

Map one program's addresses for a hot load or store. Record shape, element size, strides, alignment and the dimension that neighboring lanes traverse. Trace any transpose, cast or contiguous copy back to the public input. Check whether a view spans more bytes than the index type can represent.

- **Repeated inputs.** When query heads share a KV head, compare grouping them in nearby programs with loading once inside a larger program. Check reuse, register demand and available parallelism.
- **Layout conversion.** Compare indexing the source layout directly against paying for one conversion reused by multiple consumers. Include the conversion in the official timer when it belongs to the call.
- **Intermediate results.** For a temporary written and then read once, estimate both transfers. Check whether [fusion](kernel-fusion.md) can remove them while preserving public outputs and saved state.

Treat bytes implied by the code as an estimate. Cache hits, redundant requests and transaction granularity change measured traffic. Where counters are available, compare the same specialization and input with and without the change. Otherwise report full-call latency and the observed access pattern, leaving the hardware traffic reduction unquantified.

Check odd tails, supported non-contiguous views, different storage offsets and independent outputs across calls. Avoid paying for a full copy to accelerate just one load without measuring the net effect.
