# Stage 1 Design & Measurement Contract

## 1. Core Question

> How is a tensor represented mathematically, in NumPy, in C++ objects, and in CPU memory—and why do numerical precision and memory access patterns change correctness and performance?

## 2. Directory Layout

- `foundations/numerical_stability/` — Experiment A (Module 4): Softmax, Sigmoid, Log-Sum-Exp, finite-difference gradient check.
- `foundations/numpy_memory/` — Experiment B (Module 5): Broadcasting, View/Copy, Stride, Vectorization.
- `foundations/cpp_cache/` — Experiment C (Modules 6 & 7): C++20 RAII TensorBuffer/View, Cache Stride/Working Set, MatMul & blocking, mutex/atomic concurrency.
- `foundations/common/` — Shared Python benchmark config, warm-up/repeat runner, statistics, and CSV/JSON exporters.
- `scripts/` — Environment collection (`collect_env.py`) and benchmark/plot automation (`run_smoke_bench.py`).
- `tests/` — Python test suite (`unittest` / `pytest`). C++ tests live in `foundations/cpp_cache/tests/` and run via `ctest`.
- `reports/stage-1/` — Raw measurement samples (`raw/`), generated plots (`figures/`), experiment cards (`experiments/`), and Gate Review.
- `docs/` — Plan documents (`plan/`), generated environment baseline (`environment.md`), this contract (`design.md`), and templates (`templates/`).

## 3. Measurement & Engineering Contract (Module 0)

1. **Correctness before timing**: Every benchmark verifies an observable output or checksum against a reference before reporting latency.
2. **No silent dead-code elimination**: Pass runtime inputs and observe returned checksums outside the inner loop; inspect assembly when validating `-O2`/`-O3` effects rather than sprinkling `volatile` inside hot loops.
3. **Separate build profiles**:
   - `release` (`-O3`): performance measurements.
   - `relwithdebinfo-o2` (`-O2 -g`): optimization-level comparisons and symbol/assembly inspection.
   - `debug` (`-O0 -g`): unoptimized baseline and debugger stepping.
   - `asan` (`-O1 -g -fsanitize=address,undefined`): memory safety and UB verification.
4. **Warm-up and raw samples**: Always run explicit warm-up iterations, record all individual samples (`samples_ns`), and report `min`, `median`, `mean`, `p95`, `max`, and `stddev`.
5. **Single-variable experiments & failure preservation**: Record pre-run predictions, change one primary variable at a time, and keep failed or counter-intuitive observations with corrected explanations.
