# Compare Hygon Triton environments

Record the imported paths and versions of the operator, PyTorch, HIP runtime, Triton and its compiler distribution. Distinguish the installed package list from the modules imported in the process. Include the DTK image and host driver when available. The same Triton API can select different implementations across environments.

For an image comparison, use identical operator source, inputs, device, precision and timing. Save the actual kernel, selected configuration and cache state. If the selected tiles differ, compare a common legal tile separately before investigating code generation.

When the same specialization still differs, inspect the resource report for LDS, VGPRs, private storage and spills. A private segment alone does not identify its cause. Inspect the relevant generated code only if needed to distinguish hypotheses. Attribute an image-level change to an individual component only with a controlled component swap.

For an example of an expensive fused specialization, see [Chunk GLA](cases/chunk-gla.md).
