---
title: Stage 2｜GPU 体系结构、CUDA Runtime 与基础 Kernel｜详细学习规划
aliases:
  - Stage 2 CUDA 学习计划
  - CUDA Execution Lab
  - GPU 体系结构与 CUDA 基础
created: 2026-11-30
updated: 2026-11-30
status: planned
type: learning-stage
stage: Stage 2
stage_order: 2
roadmap: "[[AI计算系统与软硬件协同优化路线图_v3.1_Obsidian]]"
learning_method: "[[用 AI 做刻意练习：从「帮我做」到「逼我想」]]"
current_project: "Tensor & Memory Performance Lab（CUDA Execution 部分）"
progress: null
roadmap_version: "3.1"
revision: "2026-11-30 alignment"
priority: high
target_role:
  - AI Systems & Heterogeneous Computing Engineer
tags:
  - llm-inference-roadmap
  - stage-2
  - gpu
  - cuda
  - performance-engineering
  - deliberate-practice
  - experiment
cssclasses:
  - roadmap
  - learning-stage
---

# Stage 2｜GPU 体系结构、CUDA Runtime 与基础 Kernel

> [!abstract] 阶段定位
> 将 Stage 1 的资源生命周期、访存与可复现测量迁移到 GPU。通过两个基础 Kernel、搬运对照和 CPU/GPU 时间线，解释一次计算的开销来自哪里。

> [!important] 推进规则
> [[Stage 1｜数学、NumPy、C++ 与内存基础｜详细学习规划#17. Stage 1 Gate Review|Gate 1]] 通过后启动。[[#17. Stage 2 Gate Review|Gate 2]] 通过后进入[[AI计算系统与软硬件协同优化路线图_v3.1_Obsidian#6. Stage 3｜ML/DL 基础、PyTorch、Transformer 与 KV Reference|Stage 3]]，从 Gate B 开始。

## 0. v3.1 同步说明与执行契约（2026-11-30）

GPU 执行是本阶段的主线。沿用 Stage 1 的实验仓库，每次聚焦一个问题，先用可信 reference 验证结果，再记录计时和失败证据。

### 0.1 一次 Session 的刻意练习协议

闭卷画执行路径 → 写预测 → 独立实现 → 正确性测试 → Baseline → 单变量实验 → AI 追问 → 修正并安排复习。

### 0.2 三层完成信号

- **知识掌握**：能手算 Grid 和边界，解释内存层级、同步与时间口径。
- **工程验证**：两个 Kernel、有对照的搬运实验、原始数据和复现入口。
- **边界表达**：3 分钟讲清数据规模、计时范围、证据和未验证项。

## 1. 阶段目标

1. 能构建并调试 CUDA C++ 程序，正确处理资源与同步。
2. 能实现并验证 Vector Add 和 Transpose/Reduction 之一。
3. 能测量双向搬运及计算重叠，区分 Event 时间与端到端时间。
4. 能用时间线、有效带宽和理论 Roofline 解释观察并标注限制。

## 2. 唯一主问题与阶段边界

### 2.1 唯一主问题

> [!question] Stage 2 主问题
> CPU 提交的计算如何在 GPU 上执行，数据搬运、launch、访存和同步分别造成多少开销？

### 2.2 本阶段必须深入

线程组织、内存层级、Runtime 生命周期、异步依赖、基本访存优化和计时归因。

### 2.3 了解即可

Tensor Core 和矩阵数据复用、Occupancy 资源约束、理论 Roofline；真实推理 Roofline 在 Stage 5 展开。

### 2.4 当前不投入

完整 FlashAttention、手写 Tensor Core 汇编、AI 编译器源码、复杂模型优化。GEMM 可作为教学延伸，默认优先收敛必做实验。

## 3. 前置条件与环境准备

### 3.1 进入条件

- [ ] Gate 1（含 Gate A）通过或提供等价证据。
- [ ] 能用 CMake 构建 C++ 测试并解释 RAII、stride 和 baseline。
- [ ] 确认可用 CUDA GPU 与分析权限；可以使用远程 GPU。资源受限时先保存 CPU reference、边界测试与静态证据，记录 GPU 时间与计数器待实测项。

### 3.2 推荐工具

| 类别 | 推荐工具 | 本阶段用途 |
|---|---|---|
| 构建 | CUDA Toolkit、CMake、C++ 编译器 | CUDA C++ 构建 |
| 测试 | Stage 1 测试入口、Compute Sanitizer（可用时） | 正确性与内存诊断 |
| 计时 | CUDA Event、Host 单调时钟 | Kernel 与端到端计时 |
| 分析 | Nsight Systems、Nsight Compute（增强） | 时间线、访存与资源 |

### 3.3 环境基线任务

从 Stage 1 复用[[Stage 1｜数学、NumPy、C++ 与内存基础｜详细学习规划#17. Stage 1 Gate Review|Gate 1]] 的 CMake、Owner/View、RAII 和正确性证据。CPU 目标默认 C++20；CUDA 目标根据实际 Toolkit、NVCC、Host Compiler 和依赖设置 `CXX_STANDARD`、`CUDA_STANDARD`，分别验证 `.cpp` 与 `.cu`，防止构建系统无意回退。查 [NVIDIA CUDA C++ Language Support](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/cpp-language-support.html)（2026-11-30 核验）及所装版本的兼容性说明。记录 `nvcc --version`、Host Compiler 版本、CMake 配置与 smoke test 输出。驱动版本不能证明 Toolkit 已安装。

- [ ] 记录 CPU、GPU、显存、OS、驱动、Toolkit、编译参数、GPU 架构和 commit。
- [ ] 记录 PCIe/拓扑、工具权限、共享环境、输入 seed 和测量边界。
- [ ] 保存环境采集与重新运行命令。

## 4. 知识依赖图

```mermaid
flowchart TD
    A["构建与测量基线"] --> B["线程组织与 Runtime"]
    B --> C["Vector Add"]
    C --> D["Transpose 或 Reduction"]
    C --> E["Pinned Memory 与重叠"]
    D --> F["时间线与 Roofline"]
    E --> F
    F --> G["Gate 2"]
```

## 5. 建议执行方式

### 5.1 工作量参考

**90～120 小时**。通过等价证据抵扣已掌握内容。

### 5.2 每周节奏参考

| 工作类型 | 每周 8 小时示例 |
|---|---:|
| 当前实验所需原理 | 2 h |
| 编码与正确性测试 | 3 h |
| Benchmark、Profile 和复验 | 2 h |
| 报告、闭卷回忆和下周问题 | 1 h |

### 5.3 单次学习 Session 模板

用 60～120 分钟完成一次预测、最小实现或对照、复验和记录。忙碌周保留一个 60～90 分钟可完成的任务，连续两周无产出时缩小实验矩阵。

---

# 6. 模块 0｜实验方法、仓库与基线

## 6.1 学习目标

在 Stage 1 的 CMake 与测试入口上建立 CUDA 可复现实验。

## 6.2 必须学习

理解 NVCC 的 Host/Device 编译路径、Host 链接与跨 CUDA 翻译单元需要时的 Device Link。用现有 smoke test 区分 `__host__`、`__device__`、`__global__`，核对调用和标准库边界。Host 侧可按已验证标准使用容器和视图，Kernel 接口传设备可访问指针与尺寸。

编译目标、GPU 架构、CUDA 错误检查、首次初始化、预热与重复测量。

## 6.3 必做任务

- [ ] 编译最小 CUDA 程序，检查 launch 返回及同步后的执行错误；记录设备和版本；保存空载与最小数据两组计时，明确初始化是否计入。

## 6.4 AI 刻意练习

```text
我会提交自己的推导、代码或实验预测。请围绕「实验方法、仓库与基线」一次只问一个问题，
先要求我解释机制和测量边界，再用一个反例检查我的结论。等我独立尝试后再给最小提示。
```

## 6.5 自测题

冷启动和稳态有什么差异？为什么 launch 成功仍需检查同步结果？

## 6.6 完成证据

- [ ] 一键构建与测试成功，有环境报告、原始样本和失败路径。

---

# 7. 模块 1｜GPU 体系结构与线程组织

## 7.1 学习目标

能从输入 Shape 推导 Grid、Block、Thread 和边界条件。

## 7.2 必须学习

Host/Device、Context、SM、Warp/SIMT、分支分歧、指令与线程映射。

## 7.3 必做练习

- [ ] 手算 257 个元素在每块 128 线程时的覆盖；比较两种 block 大小；测试 1、127、128、129、257 及大规模输入，明确空输入处理。

## 7.4 AI 刻意练习

```text
我会提交自己的推导、代码或实验预测。请围绕「GPU 体系结构与线程组织」一次只问一个问题，
先要求我解释机制和测量边界，再用一个反例检查我的结论。等我独立尝试后再给最小提示。
```

## 7.5 自测题

逻辑线程数和同时驻留线程数有什么区别？尾块中的无效线程如何影响正确性？

## 7.6 完成证据

- [ ] 能闭卷画出线程索引和 GPU 执行路径，边界测试通过。

---

# 8. 模块 2｜CUDA Runtime 与资源生命周期

## 8.1 学习目标

独立管理设备缓冲区和异步执行所依赖的资源。

## 8.2 必须学习

cudaMalloc/cudaFree、RAII、拷贝方向、Stream/Event、同步范围、异步错误与 Host/Device 缓冲区生命周期。

## 8.3 必做练习

- [ ] 写最小 DeviceBuffer，配对 `cudaMalloc/cudaFree`；为实际使用的 Stream/Event 句柄配对创建与销毁。禁止 Copy，允许 Move 并将源句柄置空，用测试覆盖移动、失败和析构路径。检查每个 Runtime API 的返回值，区分 launch 错误与同步时报告的执行错误。异步操作引用的缓冲区须保持有效，直到 Event/Stream 证明完成后才能读取、复用或释放。

## 8.4 AI 刻意练习

```text
我会提交自己的推导、代码或实验预测。请围绕「CUDA Runtime 与资源生命周期」一次只问一个问题，
先要求我解释机制和测量边界，再用一个反例检查我的结论。等我独立尝试后再给最小提示。
```

## 8.5 自测题

Host 调用返回时 Device 已完成吗？两个 Stream 使用同一块 buffer 时怎么保证顺序？

## 8.6 完成证据

- [ ] 测试覆盖资源所有权、错误路径和读取时机，能解释一次错误同步的后果。

---

# 9. 模块 3｜Vector Add 与计时基线

## 9.1 学习目标

从 CPU reference 建立可对照的第一个 CUDA Kernel。

## 9.2 必须学习

索引与边界保护、FP32 误差阈值、GPU Event、Host Wall Time、launch overhead。

## 9.3 必做练习

- [ ] 对齐 CPU 与 GPU 输入，预设误差阈值；分别测同一 Stream 内 kernel-only Event 时间和含 H2D、Kernel、D2H 与完成等待的 Wall Time；扫描数据规模。

## 9.4 AI 刻意练习

```text
我会提交自己的推导、代码或实验预测。请围绕「Vector Add 与计时基线」一次只问一个问题，
先要求我解释机制和测量边界，再用一个反例检查我的结论。等我独立尝试后再给最小提示。
```

## 9.5 自测题

小输入为什么可能由固定开销主导？两种计时包含哪些阶段？

## 9.6 完成证据

- [ ] 有 CPU reference、非整块边界测试、多规模原始数据和计时范围说明。

---

# 10. 模块 4｜GPU 内存层级与第二个 Kernel

## 10.1 学习目标

理解访存布局和同步如何改变 Kernel 表现。

## 10.2 必须学习

有重复 dtype 或 tile 参数时，再在现有 Transpose/Reduction 加一个最小 Template Kernel 并复用 reference。阶段范围以基础 Kernel 为限，CUTLASS 和复杂泛型留到实际项目需要时。

Register、Shared、L1/L2、Global Memory、Coalescing、Bank Conflict、Occupancy 和资源约束。

## 10.3 必做练习

可在同一 Transpose tile 访问模式下比较 32×32 与带 padding 的 32×33，记录矩阵规模、缓存和 bank conflict 证据。

- [ ] 默认做 Transpose，也可二选一改做 Reduction。Transpose 对比朴素与 Shared Memory 分块，测试非方阵与非整块；Reduction 对比朴素与块内归约，固定容差并记录浮点累加顺序。

## 10.4 AI 刻意练习

```text
我会提交自己的推导、代码或实验预测。请围绕「GPU 内存层级与第二个 Kernel」一次只问一个问题，
先要求我解释机制和测量边界，再用一个反例检查我的结论。等我独立尝试后再给最小提示。
```

## 10.5 自测题

全局访存合并和 Shared Memory bank conflict 分别发生在哪里？提高 Occupancy 为什么未必更快？

## 10.6 完成证据

- [ ] 第二个 Kernel 有 reference、误差、多 Shape 结果及访存或同步解释。

---

# 11. 模块 5｜Pinned Memory、传输与重叠

## 11.1 学习目标

量化搬运成本并用时间线确认重叠。

## 11.2 必须学习

DMA/PCIe、Pageable/Pinned、H2D/D2H、异步拷贝、双缓冲、Stream 依赖及设备并发能力。

## 11.3 必做练习

- [ ] 用 RAII 封装 cudaMallocHost/cudaFreeHost。记录默认 Stream 模式与 asyncEngineCount，用独立 Stream 和明确 Event 依赖核对 H2D、D2H、Kernel 在时间线上的实际重叠。

- [ ] 固定 dtype 和数据大小，先测双向 Pageable/Pinned，再比较同步、异步单缓冲和异步双缓冲。双缓冲等待对应 Event 后复用，校验每个 chunk 的输出。

## 11.4 AI 刻意练习

```text
我会提交自己的推导、代码或实验预测。请围绕「Pinned Memory、传输与重叠」一次只问一个问题，
先要求我解释机制和测量边界，再用一个反例检查我的结论。等我独立尝试后再给最小提示。
```

## 11.5 自测题

Host 较早返回是否证明 GPU 拷贝与计算重叠？如何排除只改变了分块大小？

## 11.6 完成证据

- [ ] 有双向带宽数据、相同工作量的端到端对照和经标注的重叠或未重叠证据。

---

# 12. 模块 6｜Nsight、有效带宽与 Roofline

## 12.1 学习目标

把计时、访存和计算上界连接起来。

## 12.2 必须学习

Nsight Systems 时间线、有效字节与实际 DRAM 流量、arithmetic intensity、Tensor Core 与数据复用；Nsight Compute 作为增强。

## 12.3 必做练习

FP32 Vector Add 的算法口径约为 1 FLOP / 12 B（两读一写），用于标定低算术强度；算力拐点来自理论上界估算。

- [ ] 标注 Host API、launch、Kernel、memcpy、sync；测小型带宽基线，给 Vector Add 写明计算量与最低算法字节数，画理论上界并标明输入假设。

## 12.4 AI 刻意练习

```text
我会提交自己的推导、代码或实验预测。请围绕「Nsight、有效带宽与 Roofline」一次只问一个问题，
先要求我解释机制和测量边界，再用一个反例检查我的结论。等我独立尝试后再给最小提示。
```

## 12.5 自测题

可以用 GPU utilization 推出带宽饱和吗？缓存命中会怎样改变有效带宽和实测 DRAM 流量的关系？

## 12.6 完成证据

- [ ] 有带标注时间线、理论 Roofline 初稿、一次偏离假设的复验及本机适用边界。

---

# 13. 模块 7｜失败复验与阶段交接

## 13.1 学习目标

用独立证据解释一次与预测不同的 CUDA 性能结果，并整理后续可复用的测量入口。

## 13.2 必须学习

用单变量复验检查计时边界、缓存、传输方向或隐式同步。记录仍无法证实的归因。

## 13.3 必做练习

- [ ] 从前面的实验选一个失败假设，在相同输入下修改一个变量，保存原始数据和时间线。
- [ ] 在干净环境按 README 重跑最小测试和 Benchmark，记录依赖与未验证项。

## 13.4 AI 刻意练习

请 AI 只问一个能区分两种解释的问题。自己先写预测和复验方案，再核对证据。

## 13.5 自测题

如果双缓冲没有降低 Wall Time，怎样用时间线分别检查资源争用、分块过小和隐式同步？

## 13.6 完成证据

- [ ] 有至少一次失败预测和复验记录。能用 3 分钟说明主问题、关键数据与适用条件。

---

# 14. 主项目｜Tensor & Memory Performance Lab（CUDA Execution 部分）

## 14.1 项目问题

> [!question] 项目总问题
> 同一个计算，从 Host 提交到 Host 拿到结果，各环节的时间和资源消耗如何随 Shape、访问方式和搬运策略变化？

## 14.2 推荐目录

沿用路线图 §3 的仓库根目录。下图仅展示本阶段使用的路径，Benchmark 源码放在模块内。

```text
ai-compute-systems-lab/
├── CMakeLists.txt
├── foundations/cuda/
│   ├── include/
│   ├── src/
│   ├── tests/
│   └── benchmarks/
├── scripts/
├── tests/
├── reports/stage-2/   # 原始 CSV/JSON、图表、失败实验与 Gate Review
└── docs/
```

## 14.3 必须完成的实验

**C++ 衔接复用点**。模块 0 的 smoke test 验证编译、链接和执行限定符。实验 A（Vector Add）复用 DeviceBuffer 与 Runtime 错误检查。实验 B 用同一接口验证第二个 Kernel。实验 C 的 Pinned Buffer 用 Host RAII，双缓冲用 Stream/Event 明确资源何时可复用。实验 D 保留时间线与 Roofline，并分别记录 Host 提交和 Device 完成。

| 实验 | 基线与对照 | 交付 |
|---|---|---|
| A Vector Add | CPU reference；改变规模并对比 Event 与 E2E | 错误阈值、边界测试、时间曲线 |
| B 第二个 Kernel | 朴素与分块/共享内存版本 | 误差、访存/同步证据和多 Shape 测量 |
| C 搬运与重叠 | Pageable/Pinned；同步、异步、双缓冲逐项比较 | H2D/D2H 数据、总耗时、重叠证据 |
| D 时间线与 Roofline | 同一设置下记录 CPU/GPU 流程与带宽基线 | 标注时间线、理论上界、一次失败假设 |

预热后重复测量，保存样本、中位数和有足够样本时的分位数。分析工具采集与普通计时分开运行，记录开销及限制。

## 14.4 实验卡模板

```markdown
---
title: 实验名称
tags:
  - experiment
stage: Stage 2
project: Tensor & Memory Performance Lab（CUDA Execution 部分）
status: planned
date:
commit:
---

# 实验名称

## 实验目标

## 主问题

## 我的预期

> 在运行前写，不允许看结果后补写。

## Baseline

## 唯一主要变量

## 固定变量

## 环境

## 时间边界与 GPU 依赖

## 正确性标准

## 指标

## Warm-up 与重复次数

## 结果

## 原始数据位置

## 图表

## 失败与异常

## 原因假设

## AI 追问暴露的问题

## 下一步验证

## 最终结论

> 在指定硬件、版本、数据规模和访问模式下，方案 A 相比 Baseline 在指标 X 上变化 Y；原因证据为 Z；当条件 C 变化时，该结论可能失效。

## 已知限制

## 复现命令
```

## 14.5 README 最低要求

- [ ] 项目问题、环境及依赖、构建/测试/Benchmark 命令。
- [ ] 实验矩阵、计时口径、原始数据、关键图表及一次失败复验。
- [ ] 三个主要结论、适用条件及 Stage 3 将复用的执行观测方法。

# 15. AI 刻意练习系统

## 15.1 AI 的角色边界

先独立写推导或代码，AI 负责追问、挑错、实验设计与代码审查。

## 15.2 每个知识点的 AI 使用循环

闭卷画线程映射或时间线，预测现象，独立实现，再用反例与第二种 Shape 复验。

## 15.3 难度调节

| 表现 | 调整 |
|---|---|
| 只能背定义 | 手算小 Shape、画依赖并预测行为 |
| 能实现但归因困难 | 固定输入，单独改变一个变量 |
| 连续正确 | 增加尾块、非方阵、双缓冲复用或热状态反例 |

## 15.4 AI 输出可信度规则

CUDA 语义查官方资料，运行结论以 reference、原始样本和本机时间线验证。记录猜测和测量各自的证据。

## 15.5 AI 学习记录模板

```markdown
## AI 刻意练习记录

- 主题：
- 日期：
- 使用方法：主动回忆 / 挑错 / 只提问 / 故意留错 / 迁移 / 交叉练习
- 难度：1～5

### 我的原始回答

### AI 指出的漏洞

### 我是否验证 AI 的反馈

### 修正后的理解

### 仍无法回答的问题

### 下次复习日期
```


# 16. 复习、交叉练习与进度管理

## 16.1 间隔复习建议

学习后 1～2 天、约 1 周、约 3～4 周及 Gate 前重做闭卷题。

## 16.2 每次复习必须做什么

手算一个线程映射或传输量，画一个执行依赖，预测并复验一个边界现象。

## 16.3 交叉练习题组

- CPU Cache Line / GPU Coalescing / Shared Memory Bank。
- Host Wall Time / Event / Launch / Sync。
- Pageable / Pinned / 双缓冲 / Stream 依赖。
- 有效带宽 / DRAM 流量 / 理论 Roofline。

## 16.4 Obsidian 任务查询

```dataview
TASK
FROM ""
WHERE file.path = this.file.path
GROUP BY section
```

## 16.5 实验记录查询

实验文件 Frontmatter 约定：

```yaml
tags:
  - experiment
stage: Stage 2
project: Tensor & Memory Performance Lab（CUDA Execution 部分）
status: completed
date:
```

```dataview
TABLE status AS 状态, date AS 日期, file.link AS 实验
FROM #experiment
WHERE stage = "Stage 2"
SORT date DESC
```


# 17. Stage 2 Gate Review

## 17.1 触发条件

MVP 完成、投入达到预算上限或连续两周只有阅读而没有可运行产出时复核。

## 17.2 基线通关标准

- [ ] 独立编译运行 CUDA 程序并解释线程组织、内存层级、同步和错误路径。
- [ ] 两个基础 Kernel 有 reference、误差和多 Shape 数据。
- [ ] 一张标注 CPU/GPU 时间线和一次搬运实验，明确 Event 与端到端边界。
- [ ] 能解释 Coalescing、有效带宽与 launch overhead，并有理论 Roofline 初稿及一次失败复验。
- [ ] 记录性能、正确性和稳定性证据。模型质量及服务成本可标 N/A 并写明原因。
- [ ] 硬件或权限受限时，写明替代证据、缺失测量和结论边界；未测项目标为待实测。

## 17.3 高质量完成项

- [ ] ✦ 用 Nsight Compute 或编译资源报告解释一次性能变化，记录可用计数器及限制。

## 17.4 Review 结果

- **Pass**：基线满足并留存复现与边界，进入 Stage 3 Gate B。
- **Extend**：有关键证据缺口，缩小实验矩阵并选择一个补证任务。
- **Downgrade**：削减增强项或换最小实验配置，保留正确性和可复现性。

## 17.5 Gate Review 模板

```markdown
---
tags: [gate-review]
stage: Stage 2
status: pending
date: YYYY-MM-DD
---
# Stage 2 Gate Review
## 唯一主问题
## 最小可运行项目 / commit / 复现命令
## Reference 与正确性
## Baseline / 关键实验数据 / 图表
## 根因与失败假设
## 五维门禁（不适用项注明原因）
## 未验证事项与结论边界
## Gate 清单（基线 / 增强）
## 实际投入小时 / 剩余范围
## 结果：Pass / Extend / Downgrade
## 下一步唯一任务
```

# 18. 阶段学习清单

- [ ] 环境、构建、设备检查及原始数据入口。
- [ ] GPU 线程组织、Runtime 与 RAII。
- [ ] Vector Add 和 Transpose/Reduction。
- [ ] Pageable/Pinned 双向传输、异步与双缓冲。
- [ ] Nsight Systems 时间线、有效带宽和理论 Roofline。
- [ ] README、失败复验、3 分钟讲解与 Gate Review。

# 19. 推荐资料使用方式

按当前实验查 PMPP 的执行和访存章节、NVIDIA CUDA Programming Guide、Nsight Systems/Compute 文档。先写预测和 reference，再验证具体工具行为。

# 20. 一句话验收

> [!success] Stage 2 完成状态
> 给定一个基础 CUDA Kernel，你能复现正确结果，解释它的线程映射和内存行为，并用计时和时间线说明计算、搬运与同步各占多少开销。

