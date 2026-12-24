# InfLLMv2 Attention on BW1000

Use this case for launch failures, host-dependent sparse routing or a single-token query with very few programs. Source: [FlagAttention PR 257](https://github.com/flagos-ai/FlagAttention/pull/257), [measured implementation](https://github.com/flagos-ai/FlagAttention/commit/cd7e427c916db7dc3bdd39c0898662d02245cf5a). The later revision `7ee523b` removed a package marker.

## First restore a legal launch

In an earlier bring-up run, three apparently different failures reached the same D=128 Stage 2 kernel. Its three-stage configuration requested 67,584 bytes of LDS against a 65,536-byte limit. A two-stage candidate used 34,816 bytes and restored 29 passing tests. This was a compatibility experiment. Later schedules used different tiles and stage counts.

## Follow the dependency chain

1. **Compression.** Two sliding-window passes produce different counts for packed sequences. Bound the scratch allocation by input capacity and the grid by the API length limit. Generate actual packed offsets on the device. Skip empty windows using those offsets.
2. **Scoring and selection.** Reuse the compressed column bound and query length bound. Mask invalid positions using real lengths. Preserve the smaller-index tie break and ascending output block order.
3. **Decode.** Single-token execution exposed only 2–16 sequence and KV-head pairs. Split 64 selected block slots into eight groups, giving 16–128 independent programs on these inputs. Each group computes its local maximum, exponential sum and unnormalized weighted value sum.
4. **Merge.** Rescale valid partial sums to the same maximum in FP32, combine and normalize once. Emit zero for an entirely empty row under this API. Keep scratch and output ownership separate across calls.
5. **Chunk prefill.** At a query bound of 128 the implementation reused a tiled Stage 2 path with 32-token KV tiles, one warp and one stage for D=64 and 128. This choice addresses a different workload from single-token decode.

The optimized short-query family used BF16 inference, grouped heads and bounded packed lengths. Keep dense inputs, long prefill and out-of-family calls in the comparison. A separate long-prefill experiment specializing full-tile visibility preserved stored outputs but delivered only 0.891–0.949× before/after speedup. It was rejected.

## Historical evidence

The publication run passed 29 official correctness tests and eight additional boundary checks. The 15 BF16 end-to-end cases used the median of two Optest latency medians per case. Their mean target/latency score was **1.1758×**, with 7/15 individually passing.

| Family | Cases meeting target | Mean target / latency |
| --- | ---: | ---: |
| Dense prefill | 0/1 | 0.2004× |
| Full prefill | 0/6 | 0.7567× |
| Chunk prefill | 1/2 | 1.2337× |
| Decode | 6/6 | 1.7382× |

## Test the hypothesis again

Measure host waits separately from the split experiment. Include the merge, extra launches and scratch allocation. Sweep the split count with selection fixed. Exercise unequal lengths, a sequence shorter than the window, a batch with an empty segment, and the shapes just outside each guard. A strong Decode score can mask weak Prefill results.
