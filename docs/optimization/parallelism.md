# Partition or reorder work

Count independent programs, estimate work per program and inspect the tail. A grid smaller than the compute-unit count suggests a question about parallelism. A large grid can still leave a tail when causal scans have unequal lengths.

## Split a long reduction

Try independent ranges only if the computation admits a correct merge. For softmax over disjoint ranges, save the local maximum m, the sum of exp(score − m) and the unnormalized weighted value sum. Compute the largest valid maximum M. Multiply both sums from each valid range by exp(m − M), then add and divide once. Use the required accumulation precision.

Exclude empty ranges before subtracting maxima. Handle an entirely masked row according to the API. Preserve selection order, duplicate handling, causal visibility and any additional statistics required by the operator.

Compare one range with several split counts. Measure scratch space, extra launches and the merge in the complete call. Splitting can lose once independent heads already fill the device.

## Balance unequal scans

For a causal scan without a tight window, a later query block may visit more keys. Try mapping the longer scans to earlier program indices and distributing work across heads. This changes the mapping, with no guarantee of hardware issue order.

Keep output indexing and masks tied to logical query positions. Check grouped heads, short sequences and the non-divisible final tile. Compare tail duration and the full call against the original mapping with the same tile where possible.
