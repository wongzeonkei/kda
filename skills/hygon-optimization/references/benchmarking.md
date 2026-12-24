# Check the actual Hygon timing path

Trace the benchmark through its imported testing helper. Confirm that the installed backend is eligible for Triton timing and that the selected mode reaches it. Inspect graph availability and fallback separately for each phase. Identical operator names can hide different timer paths.

In [Parallax](cases/parallel-parallax.md), the helper changed for Prefill while Decode kept graph replay. To reproduce that comparison, make three observations where authorized.

| Run | Implementation | Timer | Interpretation |
| --- | --- | --- | --- |
| A | Original | Original | Historical context |
| B | Original | New | Control for the timer change |
| C | Candidate | New | Compare B / C for implementation speedup |

If the task freezes the helper, keep the official route and report a separate diagnostic. Record replay count, calls per graph and preallocated buffers. Do not move preprocessing outside the official boundary. An unavailable external baseline leaves that comparison unresolved even when independently defined targets can still be scored.
