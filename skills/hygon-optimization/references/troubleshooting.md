# Classify the first failure

**LDS allocation failure.** Record requested and allowed bytes for the selected specialization. Reduce staging or tile pressure in a controlled launch and inspect the compiled allocation again. In [InfLLMv2](cases/infllmv2-attention.md) three failing shapes shared a launch. Reproduce each path after fixing the first one. A launchable tile still needs accuracy and performance checks.

**Cold suite timeout.** Preserve the time limit, last completed case, toolchain and cache state. Compare collection time, reference work and first-use searches. Include backward variants if correctness computes gradients. If search dominates, consult [autotuning](autotune.md). A partial or cached run can narrow the cause but cannot certify a full cold pass.

**Illegal access or invalid values.** Stop the affected candidate. Preserve the first error and input key. Check the selected stream, bounds, packed offsets, masked rows and scratch lifetimes. Check device health before running again. Avoid resetting a shared device or stopping unrelated jobs.

**No benchmark rows.** Verify marker selection, phase, timer branch, result export and target matching. Keep unavailable external baselines distinct from missing measurements of the operator itself.
