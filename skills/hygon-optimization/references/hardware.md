# Identify the Hygon device behind a launch

Use the scheduler assignment and host inventory to map the allowed physical device to its PCI address. Check the container mapping and process visibility before interpreting a logical ordinal. On a HIP build, PyTorch can expose the device through the CUDA namespace. An ordinal alone does not identify a physical card.

On an authorized idle device, check the input device, active device and current stream before tracing a launch. A single visible card cannot prove multi-device stream correctness. Check that another device or stream cannot reuse live outputs or temporary state.

The BW1000 used in these cases reported gfx936 and 80 compute units. A particular Stage 2 launch had a 65,536-byte LDS limit. Query the current limits and actual launch metadata before using either value. LDS is on-chip storage shared by threads in a workgroup. Device-wide memory capacity cannot explain a per-workgroup LDS overflow.

Use the current compute-unit count to question an underfilled grid. Check program duration, resource use and the extra cost of splitting work. Avoid hard-coding a device name when resource or workload conditions express the actual constraint.
