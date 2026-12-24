# Chunk GLA on BW1000

Use this case when a fused output consumes many registers or when a recurrent scan exposes too little independent work. Source: [FlagAttention PR 221](https://github.com/flagos-ai/FlagAttention/pull/221), [optimized revision](https://github.com/flagos-ai/FlagAttention/commit/1bba673d1631574e2017e6a8d5b806a6caa724d4).

## What changed the decision

The forward call combines a state carried across chunks with local causal interactions. In one D=128 fused specialization the compiler reported 256 VGPRs and 400 bytes of private storage. Splitting out the local matrix makes an extra intermediate, but shortens the lifetime of values used by the output kernel. The split kept FP32 dot products and stored the local matrix in BF16 on the measured inference path.

When batch times heads was below the device's compute-unit count, the implementation prepared gate prefix sums and transformed keys across chunks before scanning state. This trades one more launch and a temporary for less work inside the recurrence. With more independent heads, the scan could consume the gate directly. A state snapshot must still represent the correct chunk boundary.

## Where the decision changes

| Input family in the historical run | Choice |
| --- | --- |
| D=64, aligned chunks and sufficient independent work | Skip a padded second value tile and combine local interactions with the output |
| D=128 | Split the output, then decide separately whether to prepare gates and keys ahead of the scan |
| D=256 | Combine work on half chunks and reuse transformed queries |
| D=512 | Reuse transformed keys and queries, with split work on the diagonal blocks |

The revision removed overrides for isolated benchmark shapes. It used shared tuning for off-diagonal work and a parallelism condition for preprocessing. A different image also changed the original result. That comparison alone cannot identify a single responsible compiler pass.

## Historical evidence

Nine BF16 fixed-length forward cases used complete 64-token chunks and no initial state or final-state request. Against revision `01529b5`, the second run's mean before/after speedup was **1.3333×**. For [B,T,H,D] = [4,4096,64,128], latency went from 10.3232 to 6.5568 ms. All nine improved, but only four met their individual targets in that run.

The original target score was 0.8215×. Two optimized runs scored 1.0785× and 1.0807×. Both correctness runs reported 11 passes and 6 skips. These results cover the combined changes. They do not isolate the cost of storing the local matrix.

## Test the hypothesis again

Compare fused and split implementations on the same compiler and one legal tile. Include preprocessing and the intermediate allocation. Hold the split fixed when testing gate preparation. Check both sides of the parallelism condition, partial chunks, initial and final state semantics, and the training fallback. Reject a split if its extra traffic erases the full-call gain.
