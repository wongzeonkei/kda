# Size tiles and pipeline stages

Separate a launch failure from slow execution. Record the failing kernel, input family, selected tile, warps, stages and reported resource demand and limit. Use the limit for the actual launch configuration.

**Shared-memory overflow.** Estimate simultaneously staged buffers from tile dimensions and element sizes. The compiler can add padding, conversions or scratch storage. Check the compiled requirement. Change one of stage count, tile width or work per program and recompile the failing specialization. A shallower pipeline may reduce overlap even if it restores launchability.

**Padding.** Compare valid rows and columns with the tile actually processed. Try a smaller query tile when the sequence is short or a head dimension rounds up substantially. Recompute the grid, check masked loads and stores, and test both sides of the boundary.

**Different toolchains.** Hold source, inputs and launch metadata fixed. Verify the imported compiler and device target. Compare selected code and resource use where available. A whole-image comparison cannot isolate which compiler component caused the change.

After a legal launch, verify the reference, neighboring sizes, fallback and full-call latency. Keep a resource fix distinct from any later speed optimization.
