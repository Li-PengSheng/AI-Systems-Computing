---
title: Exp-00｜Module 0 工具链验证与空载/最小数组计时
tags:
  - experiment
stage: Stage 1
project: Tensor & Memory Performance Lab（CPU 部分）
status: completed
date: 2026-12-09
commit: a95edfe
---

# Exp-00｜Module 0 工具链验证与空载/最小数组计时

## 实验目标

验证 Stage 1 仓库的 C++20（CMake + CTest + ASan/UBSan）与 Python 基准测试工具链可一键构建、运行正确性检查、保存原始样本并记录环境基线。

## 主问题

空载计时开销与 262,144 个 `float32` 元素（1 MiB）的顺序求和在 Python 3.12 与 C++20 (`-O3`) 下各自需要多少时间，计时器与检验和机制是否正常工作？

## 我的预期

- C++20 `std::chrono::steady_clock` 空载开销应在数十纳秒量级；
- 262,144 个 `float32` 顺序求和在 C++ Release (`-O3`) 下应显著快于 Python stdlib `array.array('f')` `sum()`。

## Baseline

- 空载调用 (`py_null_load`, `cpp_null_load`) 作为各自计时框架开销基线。

## 唯一主要变量

- 执行语言与容器实现：Python 3.12 `array.array('f')` + `sum()` vs C++20 (`-O3`) `std::vector<float>` + `std::span<const float>`。

## 固定变量

- 数据规模：`262144` 个 `float32` 元素（1 MiB，元素值 `(i % 1024) * 0.25f`）
- 预热次数：`warmup = 3`
- 重复次数：`repeats = 10`
- 正确性校验和：`33521664.0`

## 环境

- 详见 [docs/environment.md](file:///home/myu/code/system-computing/docs/environment.md)
- CPU：`Intel(R) Core(TM) i7-14700F`（WSL2 Ubuntu 24.04.5 LTS）
- 编译器：`GCC 13.3.0`（Release `-O3`）
- Python：`3.12.3`（当前未安装 `numpy`/`pytest`，使用 stdlib `array`/`unittest` 验证工具链）

## 正确性标准

- C++ CTest（Release 与 ASan+UBSan）全部通过；
- Python `unittest` 冒烟测试全部通过；
- `py_min_array_sum` 与 `cpp_min_array_sum` 的校验和均严格等于 `33521664.0`。

## 指标

- `min_ns`、`median_ns`、`mean_ns`、`p95_ns`、`max_ns`、`stddev_ns` 与全部原始 `samples_ns`。

## Warm-up 与重复次数

- `warmup_runs = 3`，`measured_runs = 10`。

## 结果

| Case | Size | Median (us) | P95 (us) | Min (us) | Max (us) | Checksum |
|---|---:|---:|---:|---:|---:|---:|
| `py_null_load` | 0 | 0.052 | 0.257 | 0.048 | 0.257 | 1.0 |
| `py_min_array_sum` | 262144 | 1090.26 | 1189.97 | 989.46 | 1189.97 | 33521664.0 |
| `cpp_null_load` | 0 | 0.014 | 0.070 | 0.012 | 0.070 | 1.0 |
| `cpp_min_array_sum` | 262144 | 99.19 | 117.02 | 99.17 | 117.02 | 33521664.0 |

## 原始数据位置

- [smoke_python.json](file:///home/myu/code/system-computing/reports/stage-1/raw/smoke_python.json)
- [smoke_python.csv](file:///home/myu/code/system-computing/reports/stage-1/raw/smoke_python.csv)
- [smoke_cpp.json](file:///home/myu/code/system-computing/reports/stage-1/raw/smoke_cpp.json)

## 图表

- N/A（Module 0 冒烟验证不作图）。

## 失败与异常

- 初版 C++ 测试使用 `<cassert>` 的 `assert()`，在 `Release` / `RelWithDebInfo`（定义 `NDEBUG`）构建时被预处理器移除并触发 `-Wunused-variable`；已替换为始终求值的 `LAB_CHECK` 宏。
- 初版 C++ JSON 导出使用 `std::ostringstream` 默认 6 位精度，导致 `33521664` 被序列化为 `3.35217e+07`；已设置 `std::setprecision(15)`。

## 原因假设

- `std::array` / `array.array` 通过 Python 解释器逐元素拆箱累加引入循环解释开销；C++ `-O3` 直接连续访问 `float` 内存并累加。

## AI 追问暴露的问题

- 待在首次 AI 刻意练习中补充记录（例如：1 MiB 数组仍可装入 L2/L3 缓存，不能直接外推到跨 DRAM 的大规模数组）。

## 下一步验证

- 运行 `uv sync` 安装 `numpy`、`matplotlib`、`pytest`，开始 Week 1 `TensorBuffer2D` RAII/Copy/Move/ASan 测试与 Exp A/B/C。

## 最终结论

> 在当前 WSL2 Ubuntu 24.04（i7-14700F、GCC 13.3.0 `-O3`、Python 3.12.3）环境下，Module 0 工具链（环境采集、Release/ASan 双配置 CTest、Python 测试、空载与 262,144 元素 `float32` 顺序求和基准与原始数据落盘）已验证通过；当尚未安装 `numpy` 时 Python 端仅代表 stdlib `array.array` 基线，不代表 NumPy 向量化性能。

## 已知限制

- 当前处于 WSL2 环境，`cpufreq` 与 `perf` 硬件 PMU 不可用；
- 当前虚拟环境尚未执行 `uv sync`（无 `numpy`/`pytest`/`matplotlib`）。

## 复现命令

```bash
make env && make test && make benchmark
```
