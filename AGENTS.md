# KDA operator work

Keep this checkout reusable. Run benchmarks, edit kernels and save raw evidence in the operator workspace. Use the active task's permissions, reference, input families and promotion criteria. Write repository contributions in English and follow [CONTRIBUTING.md](CONTRIBUTING.md).

- For a failing port, start with [the porting guide](docs/operator-porting.md). For performance work, use [the optimization guide](docs/operator-optimization.md) to establish the actual dispatch, timed boundary and bottleneck.
- Match the observed symptom in [the index](docs/INDEX.md). Open one relevant guide. Load a backend skill or a case only when its evidence could change the next experiment. Avoid reading whole reference directories.
- For Hygon DCU tasks, use the [Hygon skill](skills/hygon-optimization/SKILL.md) and select a single relevant reference with `python scripts/kda_lookup.py --backend hygon <topic> --read`. Skip this skill for other targets.
- Record why the comparison is relevant, one prediction and what would disprove it. Keep historical measurements separate from current results. Restore the last accepted candidate after a failed experiment.
- When working outside this checkout, use [the starter prompt](prompts/basic-flow.md) with the path to this KDA checkout. Instructions here do not automatically apply in another repository.
