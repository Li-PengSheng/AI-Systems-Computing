# AI-Systems-Computing — Tensor & Memory Performance Lab (Stage 1)

Stage 1 workspace for **AI Systems & Heterogeneous Computing**, focused on the core question:

> **一个张量在数学上是什么、在 NumPy 和 C++ 中如何表示、在 CPU 内存中如何存放，以及数值精度和访问模式为什么会改变结果与性能？**

Detailed plans live under [docs/plan/](file:///home/myu/code/system-computing/docs/plan/).

## Repository Structure

```text
.
├── CMakeLists.txt              # Root C++20 build entry
├── CMakePresets.json           # release / relwithdebinfo-o2 / debug / asan presets
├── Makefile                    # Unified one-command workflows
├── pyproject.toml              # Python 3.12+ dependencies & pytest config
├── foundations/
│   ├── common/                 # Unified Python benchmark config, runner & exporters
│   ├── numerical_stability/    # Experiment A stubs (Softmax, Sigmoid, LogSumExp, GradCheck)
│   ├── numpy_memory/           # Experiment B stubs (Broadcasting, View/Copy, Stride, Vectorization)
│   └── cpp_cache/              # Experiment C C++20 library, tests & benchmarks
├── scripts/                    # Environment capture & benchmark automation
├── tests/                      # Python unit & experiment tests
├── reports/stage-1/            # Raw CSV/JSON samples, figures, experiment cards & Gate Review
└── docs/                       # Plans, environment baseline, design contract & templates
```

## Quick Start

1. **Generate environment baseline** (`docs/environment.md`):
   ```bash
   make env
   ```
2. **Install Python dependencies** (when ready for NumPy / Matplotlib / pytest):
   ```bash
   uv sync
   ```
3. **Run correctness tests** (C++ Release CTest + C++ ASan/UBSan CTest + Python tests):
   ```bash
   make test
   ```
4. **Run Module 0 toolchain smoke benchmark** (null-load + minimal array sum):
   ```bash
   make benchmark
   ```

## Stage 1 Experiment Status

- **Module 0 (Toolchain & Baseline)**: Scaffold ready (`make env`, `make test`, `make benchmark`)
- **Experiment A (Numerical Stability)**: Skeleton ready in `foundations/numerical_stability/`
- **Experiment B (NumPy Memory & Vectorization)**: Skeleton ready in `foundations/numpy_memory/`
- **Experiment C (C++20 RAII Buffer, Cache & MatMul)**: Starter library/tests ready in `foundations/cpp_cache/`
- **Gate Review**: Pending — template at [docs/templates/gate_review.md](file:///home/myu/code/system-computing/docs/templates/gate_review.md)
