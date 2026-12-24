# Choose a fusion boundary

Draw the producer, intermediate tensor and consumers. Mark which values are public, reused by backward, or still live at the next reduction. Estimate avoidable temporary reads and writes separately from measured traffic.

- **Fuse** when the producer and consumer share a tile and the intermediate has no other required use. Check recomputation across programs and the lifetime of accumulators.
- **Split** when the fused specialization spills or prevents a useful tile. Materialize the smallest intermediate at the contract's precision. Compare extra traffic and launch cost against resource relief.
- **Hoist independent work** out of a serial recurrence when it can run across chunks. Budget the extra workspace and distinguish the incoming state of each chunk from its outgoing state.

Test one boundary at a time. Hold input layout, masks, accumulation, return values and timing fixed. Compare the actual specializations, inspect register or spill evidence if it could resolve the choice, and check short and long shapes. A faster consumer can lose after adding preprocessing. Compare the entire chain including state writes and layout conversion.
