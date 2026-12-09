# Stage 1 Environment Baseline

- Generated at: `2026-12-09 02:45:35 UTC`
- Regenerate command: `make env` (or `python3 scripts/collect_env.py`)
- Git Commit: `a95edfe17e0841ade9ad9fb1a8584d4b989f7b25 (dirty)`

## 1. OS, Kernel & Runtime Context

- OS: `Ubuntu 24.04.5 LTS`
- Kernel: `6.18.58.1-microsoft-standard-WSL2` (`x86_64`)
- Full `uname -a`: `Linux sandbox 6.18.58.1-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026 x86_64 x86_64 x86_64 GNU/Linux`
- Virtualization / WSL / Container: `WSL2 (distro=Ubuntu), systemd-detect-virt=wsl`

## 2. CPU, Cache, Memory & NUMA

- CPU Model: `Intel(R) Core(TM) i7-14700F`
- Logical CPUs: `28`
- Threads per core: `2`
- Cores per socket: `14`
- Sockets: `1`
- L1d Cache: `672 KiB (14 instances)`
- L1i Cache: `448 KiB (14 instances)`
- L2 Cache: `28 MiB (14 instances)`
- L3 Cache: `33 MiB (1 instance)`
- Total Memory: `7.75 GiB (8128592 kB)`
- NUMA Topology: `online_nodes=0 (numactl not installed)`
- CPU Frequency Governor: `N/A (cpufreq not exposed in current kernel/hypervisor)`

## 3. Compilers, Build System & Python Toolchain

- Python (`/usr/bin/python3.12`): `3.12.3`
- `uv`: `uv 0.13.6 (x86_64-unknown-linux-gnu) (/home/myu/.local/bin/uv)`
- `numpy`: `not installed in current interpreter`
- `matplotlib`: `not installed in current interpreter`
- `pytest`: `not installed in current interpreter`
- `g++`: `g++ (Ubuntu 13.3.0-6ubuntu2~24.04.1) 13.3.0 (/usr/bin/g++)`
- `clang++`: `not installed`
- `cmake`: `cmake version 3.28.3 (/usr/bin/cmake)`
- `ctest`: `ctest version 3.28.3 (/usr/bin/ctest)`
- `make`: `GNU Make 4.3 (/usr/bin/make)`

## 4. Profiling & Diagnostic Tools

- `perf`: `not installed`
- `gdb`: `not installed`
- `valgrind`: `not installed`
- `nvidia-smi`: `NVIDIA System Management Interface -- v610.47.03 (/usr/lib/wsl/lib/nvidia-smi)`

## 5. CMake Build Presets & Compile Flags

| Preset | Build Type | Key Flags | Purpose |
|---|---|---|---|
| `release` | `Release` | `-std=c++20 -O3 -DNDEBUG -Wall -Wextra -Wpedantic` | Performance measurement |
| `relwithdebinfo-o2` | `RelWithDebInfo` | `-std=c++20 -O2 -g -DNDEBUG` | `-O2` vs `-O3` & symbol inspection |
| `debug` | `Debug` | `-std=c++20 -O0 -g` | Unoptimized baseline & debugging |
| `asan` | `RelWithDebInfo` | `-std=c++20 -O1 -g -fsanitize=address,undefined -fno-omit-frame-pointer` | Memory safety & UB checks |

## 6. Known Environment Limitations

- Under WSL2, `cpufreq` sysfs and hardware PMU counters (`perf`) may be unavailable or restricted; record missing metrics explicitly rather than guessing.
- If Python packages (`numpy`, `matplotlib`, `pytest`) show `not installed`, run `uv sync` in the repository root and re-run `make env`.
