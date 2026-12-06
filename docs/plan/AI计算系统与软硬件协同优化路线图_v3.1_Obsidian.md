---
title: "AI 计算系统与软硬件协同优化路线图"
version: "3.1"
based_on: "AI 计算系统与软硬件协同优化路线图 v3.0"
original_base: "LLM 推理系统与硬件感知能力整合路线图 v2.2"
date: 2026-11-30
horizon: "2027–2030"
status: active
current_stage: "待基线评估（默认 Stage 1）"
current_project: "Tensor & Memory Performance Lab"
progress: null
tags: [ai-systems, heterogeneous-computing, gpu, performance, roadmap]
---

# AI 计算系统与软硬件协同优化路线图 v3.1

> [!abstract] 战略定位
> 以计算系统与异构计算为长期职业方向，以 LLM 推理为未来 1–2 年主要实践载体，以 C++、Linux、计算机体系结构、并行计算和性能工程建立可迁移的技术深度。2029–2030 年按实际工作环境与兴趣选择一个专业分支，不同时进攻多个领域。

**目标职业定位：AI Systems & Heterogeneous Computing Engineer（AI 计算系统与异构计算工程师）。**

这不是转向芯片前端设计的路线，也不是以通读框架源码、刷课程或掌握更多 API 为目标。长期价值来自理解计算、访存、通信、同步及资源管理的真实约束，能够用正确性与性能证据改进系统。

## 0. 版本变更

### 0.1 v3.1 相对 v3.0：AI 基础门禁修订（不重排 Stage）

> [!important] 不以学历代替能力验证
> CS 本科与 Data Science 硕士说明曾有相关学习机会，不证明当前已掌握数学、ML 或 DL。以独立实现、解释和测试为准；已达标可直接提交证据，未达标只补缺口。不是取消 AI 基础，也不是恢复完整算法研究路线。

- 保留 Stage 1 → 2 → 3 的硬件优先顺序：先建立 CPU/GPU 执行直觉，再将其用于模型计算语义；基础数学仍在 Stage 1 必修。
- 在 Gate 1 增加 **Gate A（数学与数值基础）**；在 Stage 3 前置实验增加 **Gate B（ML/DL 与 PyTorch 基础）**；在 Stage 3–4 增加 **Gate C（完整模型语义、最小训练与推理验证）**。A/B/C 是现有 Stage 的子门禁，不新增阶段或并行项目，与职业分支 A/B/C 无关。
- NumPy 两层 MLP、PyTorch 训练/验证、tiny Transformer 最小训练均须有实验证据；可复用同一代码与数据，不要求完整预训练、独立训练平台或追求模型榜单提分。
- 新增工时预算按未通过基线者估计；已掌握内容可通过 Gate 直接抵扣。十阶段、单主线、五维门禁、远期三选一不变。

### 0.2 v3.0 相对 v2.2 的历史变更

| 保留 | 调整 | 延后或移出必修 |
|---|---|---|
| 10 个 Stage、4 条长期工作流、单主线/单项目/单问题 | C++、CPU 内存、Linux 工具与体系结构从 Stage 1 开始；CUDA Runtime 与基础 Kernel 前移至 Stage 2 | RTL、Verilog、FPGA、ASIC、PCB 不进入主线 |
| Gate Review、五维质量门禁、Roofline、失败实验与复现规范 | Stage 2–4 压缩经典 ML、完整训练流水线与微调；v3.1 明确保留最小 ML/DL 训练、推理语义和固定质量回归集 | 完整预训练、LoRA/QLoRA 只按实际需要开展 |
| KV representation/allocation/reuse/tiering/transfer、低精度、Compiler/Graph Runtime | Stage 5–7 成为技术深度中心；复用已有 Gateway 和 Sidecar，而非再建服务框架 | MLIR 深入、RDMA/GPUDirect 实操、端侧工具链留给一个专业分支 |
| 单机数据通路和硬件条件化分布式实验 | 开源、简历和工程表达贯穿各阶段 | 第二套引擎源码通读、完整 FlashAttention、独立 MoE 专题 |

原版记录的 Stage 1 / progress 0 不代表当前真实进度。先做基线验证，已能独立复现且有证据的内容直接跳过，不重复学习。v3.1 不是增加一套并行课程，而是补齐必要 AI 基础的退出标准。

## 1. 战略、能力、载体、执行四层

```mermaid
flowchart TD
    A[长期方向: AI Systems 与异构计算] --> B[核心能力: C++ / Linux / 体系结构 / 并行计算 / 性能工程]
    B --> C[主要载体: LLM 推理系统]
    C --> D[执行: 一个项目 / 一个主问题 / 一套证据]
    C --> E[未来专业化: 三选一]
    E --> F[Compiler / Runtime / Kernel]
    E --> G[数据中心系统与高速互联]
    E --> H[端侧异构计算与实时推理]
```

### 1.1 深度边界

| 层级 | 必须达到的深度 |
|---|---|
| C++ / Linux | 能独立管理对象与资源生命周期、构建调试程序、定位 CPU 与并发问题；理解 ABI、链接、虚拟内存与基础 I/O |
| 体系结构 | 理解 ISA 与微架构差异、流水线、Cache/局部性/一致性、NUMA、SIMD/SIMT、GPU 内存层级、Tensor Core/矩阵数据复用；通过实验证实访问与带宽约束 |
| GPU 并行计算 | 能写 CUDA C++ / Triton 算子、验证正确性、解释访存/同步/资源占用，定位 launch/runtime/compute/memory 瓶颈 |
| AI 模型与推理 | 能解释损失、梯度、训练/推理语义，独立实现并验证小型模型；能推导 Attention shape、KV 容量与生命周期，解释 Prefill/Decode、调度、低精度、质量回归与成本 |
| Runtime / 数据通路 | 能分析图编译、CUDA Graph、引擎执行路径；理解 DMA/PCIe、KV offload、跨设备通信与重叠 |
| 硬件设计 | 理解数字逻辑、ISA、脉动阵列等原理即可；不学习 HDL、综合布线、芯片验证和工艺 |

### 1.2 AI 基础深度边界（模型语义与硬件执行双基础）

| 深度 | 内容 | 最低证据 |
|---|---|---|
| 必须深入 | 线性代数、链式法则、概率分布与期望/方差、数值稳定性、Tensor、Attention、Transformer、自回归、KV、量化 | 能推导关键 shape、FLOPs、字节数和数值误差；有 reference 与测试 |
| 必须最小实操 | 线性/逻辑回归直觉、MLP、损失函数、反向传播、SGD/Adam、Autograd、训练/验证、过拟合、正则化、混合精度、模型评估 | 手写 MLP 梯度、有限差分检查、小模型训练/验证、训练与推理 profile、质量回归 |
| 原理理解，按需补齐 | CNN/RNN、树模型、LoRA、DDP/FSDP、强化学习与对齐、多模态 | 能解释用途与资源约束；不独立开课或新项目 |
| 暂不投入 | 传统 ML 算法百科、完整预训练数据工程、大规模 RLHF、调参竞赛、Agent/RAG 框架 | 仅在具体工作问题需要时重新评估 |

AI Systems 工程师不仅要知道计算图中数据如何流动，还要知道训练目标、数值正确性、模型质量和计算语义为什么约束优化。无需证明一般收敛定理或研究新算法，但必须能判断小模型是否学到了目标、是否出现过拟合/梯度异常、优化是否改变模型行为。

### 1.3 反漂移原则

- 任何时候只有一个活跃 Stage、一个主项目、一个主要问题。四条工作流只是代码目录，不是四条并行学习任务。
- 先语义、后优化：明确输入/输出和 shape → 正确性 baseline → 可复现测量 → 瓶颈假设 → 单变量实验 → 结论。
- 基础 CUDA 教学 Kernel 可提前；模型相关 Kernel 优化必须先有模型语义、正确性基准与实际热点证据。
- 不以掌握所有底层技术为目标。CUDA 是并行计算的学习入口，不等于终身绑定 NVIDIA；其他硬件只在具体实验/岗位需要时接入。
- 遇到新热点：写入 Backlog，只有能回答当前主问题或存在生产需求时才进入项目。
- 不因硬件不足阻塞共同基础；模拟、理论和真实硬件测量必须分别标记。

## 2. 四年战略窗口与时间预算

日期是决策窗口而不是强制通关期限。求职和生产工作是独立现实约束，不能假定每周都有固定空闲时间。

| 窗口 | 目标 | 实践阶段 | 退出证据 |
|---|---|---|---|
| 现在–2027 年中（参考） | 入局与系统基础下沉 | Stage 1–2 | C++/CPU Cache、GPU 内存和执行时间线的可复现实验 |
| 2027 年中–2028 年底（参考） | 以推理系统串联软硬件 | Stage 3–8，按进度可延伸 | 一个端到端推理瓶颈定位 + 一个实际 Kernel/Runtime 对照 + KV 数据搬运实验 |
| 2029–2030 | 专业化，而非继续广度扩张 | Stage 9–10 收敛、选择 A/B/C | 与实际岗位相关的深度项目、生产或开源证据 |

### 2.1 共同主线工作量（规划估计，不是课程工时承诺）

| Stage | 基线投入（小时） | 主要产出 |
|---|---:|---|
| 1 | 85–130 | CPU/C++ Memory Lab + 数学门禁 |
| 2 | 90–120 | CUDA Execution Lab |
| 3 | 80–120 | MLP / PyTorch 基础 + Mini Decoder / KV 验证 |
| 4 | 35–60 | Tiny Transformer 最小训练 + 质量回归集 |
| 5 | 85–115 | Inference Benchmark Suite |
| 6 | 90–120 | 真实引擎 + Sidecar 准入与观测 |
| 7 | 140–200 | Kernel & Runtime Lab |
| 8 | 70–100 | KV Data Path + Runbook |
| 9 | 45–75 | 多 worker/KV 模拟与条件化实测 |
| 10 | 30–45 | 作品集与开源证据 |
| **合计** | **750–1085** | 不含专业分支的深入、求职面试及生产工作 |

以每年 44 个有效学习周估算，每周 6/8/10 小时分别约为 264/352/440 小时。按每周 6/8/10 小时估算，共同主线分别约需 2.8–4.1 / 2.1–3.1 / 1.7–2.5 年（未计求职、专业化与实际工作等价抵扣）。本次新增预算约 30–70 小时，已具备证据可跳过；每周 6–8 小时时不强行保证 2028 年底完成所有阶段。优先完成 Stage 1–7 的核心证据，压缩 Stage 8–9 的增强项。工作中已经完成且可合法复盘的等价实验可抵扣个人学习任务，但不公开公司机密。

### 2.2 每周节奏（示例：8 小时）

| 时间 | 任务 |
|---|---|
| 2 h | 当前问题所需原理 / 文档 |
| 3 h | 编码、测试、最小实现 |
| 2 h | Benchmark、Profile、失败复验 |
| 1 h | 报告、复盘、下周唯一问题 |

忙碌周优先保留一个 60–90 分钟可完成的实验任务。连续两周无产出触发范围缩减，不靠增加课程解决。

## 3. 总体路线与项目组织

```mermaid
flowchart TD
    S1[1 C++ / CPU 内存与体系结构] --> S2[2 CUDA 执行与基础 Kernel]
    S2 --> S3[3 ML-DL / PyTorch / Transformer / 推理语义]
    S3 --> S4[4 最小模型训练 / 质量基线]
    S4 --> S5[5 KV / 低精度 / Roofline]
    S5 --> S6[6 推理引擎与调度]
    S6 --> S7[7 Kernel / Compiler / Runtime]
    S7 --> S8[8 Linux I/O / KV Offload]
    S8 --> S9[9 分布式 KV / P-D]
    S9 --> S10[10 作品集与职业决策]
    S10 --> A[选 A: Compiler / Runtime / Kernel]
    S10 --> B[选 B: Datacenter Systems]
    S10 --> C[选 C: Edge / NPU]
```

保留现有 [ai-gateway-monitor](https://github.com/Li-PengSheng/ai-gateway-monitor) 和 [Distri-Inference-Sidecar](https://github.com/Li-PengSheng/Distri-Inference-Sidecar)，新建一个实验 Monorepo，不重复建设 Gateway/K8s 平台。

```text
ai-compute-systems-lab/
├── README.md
├── CMakeLists.txt
├── pyproject.toml
├── foundations/   # 工作流 1: C++、CPU、CUDA 基础（S1–2）
├── model/         # 工作流 2: MLP、PyTorch、Transformer、KV reference、质量回归（S3–4）
├── inference/     # 工作流 3: benchmark、engine、admission（S5–6）
├── kernels/       # 工作流 4: CUDA、Triton、compiler/runtime（S7）
├── data_path/     # 工作流 4: KV offload、distributed simulator（S8–9）
├── scripts/
├── tests/
├── reports/       # 原始 CSV/JSON、图表、失败实验、Gate Review
└── docs/          # 设计、复现、runbook、portfolio（持续维护）
```

项目版本需独立固定；可以通过脚本拉取指定 commit 或容器镜像，不要求将两个旧仓库全部复制到新仓库。Notebook 只用于探索；正式实验应有 CLI/Make/CMake 入口。S1–2 每次实验允许只依赖 CPU/GPU 小程序，不必强行包装成推理 API。

## 4. Stage 1｜C++、CPU 内存与计算机体系结构

**主问题**：相同的数学计算为什么会因为内存布局、访问顺序和编译方式产生不同的性能？

**主项目：Tensor & Memory Performance Lab（CPU 部分）**

- C++20 实用子集：编译/链接、栈堆、RAII、值/引用、Move、`vector`、`span`、智能指针、错误处理；CMake、GDB、ASan/UBSan。并发只掌握 mutex/atomic 的基本语义与最小测试，不写无锁库。
- CPU 体系结构：指令与流水线直觉、Cache Line、L1/L2/L3、局部性、Cache coherence、虚拟内存/TLB、NUMA、内存对齐、SIMD；理解编译器向量化与访存的关系。
- 数值基础：线性代数与张量、dtype、浮点舍入/溢出、stable softmax、log-sum-exp、NumPy/PyTorch stride、view/copy/contiguous。补齐梯度与链式法则、概率分布、期望/方差、交叉熵和梯度下降直觉；不系统重学经典 ML 算法。

**必做实验**

1. 用 RAII 实现或封装简单二维 Tensor/Buffer（禁止不必要的自制 allocator）；验证越界、所有权、move 后状态、shape/stride。
2. 连续访问 vs 跨步访问，改变数组规模跨越缓存层级；用 `perf stat` 或平台等价计数器记录 cache misses、cycles、instructions 等可用事件，结合时间解释局部性。
3. 朴素矩阵乘 vs 交换循环/分块；固定 dtype 和 shape，与可信 reference 比较；观察 `-O2/-O3` 与编译器向量化，明确哪些性能变化源于编译而非算法。
4. 普通 vs 稳定 Softmax、FP32 vs 低精度参考、非连续视图与复制；记录数值误差和失败输入。

### 4.1 Gate A｜数学与数值基础（Gate 1 的必修子门禁）

先闭卷自测，再按缺口补齐；预计新增 5–20 h。不要求证明抽象数学定理。

- [ ] 能计算矩阵乘法与广播的 shape，推导简单矩阵运算 FLOPs、张量字节数及 stride。
- [ ] 能用链式法则推导简单复合函数及线性/逻辑回归或两层网络中的一项梯度，解释梯度下降更新方向。
- [ ] 能解释概率分布、期望、方差、最大似然与交叉熵的基本关系，知道 logits 与概率的区别。
- [ ] 能独立实现 Stable Softmax / Log-Sum-Exp 并与可信 reference 对照；构造极端 logits，解释溢出、舍入和误差。

**证据**：一份简短推导笔记、可执行 NumPy 测试和数值误差报告；复用本阶段 Softmax/Tensor 实验，不另建项目。

**Gate 1**

- [ ] Gate A 已通过，数学缺口已用实验或既有独立证据补齐。

- [ ] 能独立构建、调试 C++ 程序，测试所有权与内存错误。
- [ ] 能用数据解释 stride、Cache 与矩阵遍历方式的关系。
- [ ] 有至少三组可复现对照（含数值正确性）和一条失败假设。
- [ ] 能区分理论 Cache 结构与本机实际计数；权限不足时说明替代证据。
- [ ] ✦ 能读一段生成汇编或向量化报告，解释优化收益边界。

**不做**：模板元编程、手写 STL、Linux 内核开发、完整数字逻辑课程、全量数学/ML 教材。

**资源（按需）**：CSAPP 内存/链接/程序优化章节；OSTEP 虚拟内存与并发章节；Computer Organization and Design 内存层次、并行与指令章节；cppreference。书只作为当前问题的参考，不从头到尾串读。

## 5. Stage 2｜GPU 体系结构、CUDA Runtime 与基础 Kernel

**主问题**：CPU 提交的计算如何在 GPU 上执行，数据搬运、launch、访存和同步分别造成多少开销？

**主项目：Tensor & Memory Performance Lab（CUDA Execution 部分）**

- Host/Device、Context、Grid/Block/Thread、Warp/SIMT、SM、Register/Shared/L1/L2/Global Memory、Coalescing、Bank Conflict、Occupancy 基础。
- `cudaMalloc` / `cudaFree`、RAII 封装、`cudaMemcpy`/`cudaMemcpyAsync`、Stream/Event、Pinned vs Pageable、DMA/PCIe、同步与错误检查；Nsight Systems、Nsight Compute 入门。
- 理解 Tensor Core 与数据复用（不要求写汇编），理解 arithmetic intensity 与 Roofline 上界；阶段 5 再将其用于真实推理。

**必做实验**

1. Vector Add：从 CPU reference 到 CUDA，测多种数据大小、GPU Event 时间与端到端 Wall Time（包括必要传输），验证边界元素。
2. Reduction 或 Transpose（二选一）：朴素 vs 分块/共享内存，解释访存/同步影响；GEMM 仅作可选教学延伸，避免重复 Stage 7。
3. Pageable vs Pinned H2D/D2H，不同大小；比较同步、异步与双 buffer 的拷贝/计算重叠，记录实际是否发生 overlap。
4. 用 Nsight Systems 标注 host 调用、launch、GPU kernel、memcpy 与 sync；做一个小型带宽测量和理论 Roofline 初稿。

**Gate 2**

- [ ] 能独立编译运行 CUDA 程序，能解释线程组织、内存层级与同步。
- [ ] 至少两个基础 Kernel 有 reference、误差和多 shape 测量。
- [ ] 有一张标注 CPU/GPU 时间线和一次搬运实验，区分 kernel time 与端到端时间。
- [ ] 能解释 coalescing、有效带宽与 launch overhead 的基本影响；不把 GPU utilization 等同于带宽饱和。
- [ ] ✦ 能用 Nsight Compute/编译资源报告解释一次性能变化；权限限制则记录未验证项。

**不做**：完整 FlashAttention、手写 Tensor Core 汇编、AI 编译器源码、复杂模型优化。

**资源**：Programming Massively Parallel Processors（PMPP）、NVIDIA CUDA Programming Guide、Nsight Systems/Compute 文档。

## 6. Stage 3｜ML/DL 基础、PyTorch、Transformer 与 KV Reference

**主问题**：从梯度与计算图到自回归模型，每次训练或推理究竟计算、读取和保存什么？

**主项目：Mini Decoder Execution Trace**（先做同一项目的 MLP/PyTorch 前置实验，再做 Decoder）

### 6.1 Gate B｜ML/DL 与 PyTorch 基础（进入 Decoder 实验前）

预计新增 15–30 h；仅做最小实现。使用合成分类数据或小型公开数据，固定 seed、train/validation split 和 reference，不以准确率竞赛为目标。

- [ ] 用 NumPy 实现两层 MLP：Linear → ReLU（或其他明确激活）→ Linear，使用稳定交叉熵；手写 forward、backward、SGD 更新。
- [ ] 在平滑点用中心有限差分检查梯度，并与相同权重和输入的 PyTorch Autograd 对照，事先约定误差阈值。
- [ ] 能解释线性/逻辑回归、分类损失、学习率、梯度下降、SGD/Adam、泛化、过拟合与正则化；不重刷算法百科。
- [ ] 用 PyTorch 完成短训练/验证循环（`zero_grad`、`backward`、`step`、`train`/`eval`、`no_grad`），保存并恢复模型与 optimizer state；复现一个忘记清梯度、学习率过大或过拟合的失败案例。
- [ ] 用相同输入对比训练与推理的计算图、执行时间和显存；区分参数、激活、梯度、优化器状态与 allocator reserved/allocated。GPU 不支持时可先用 CPU 解释计算图，GPU 显存结论待实测。
- [ ] 理解 AMP、FP16 loss scaling、溢出与 NaN/Inf；硬件支持时做一次简短 AMP 对照，否则记录未验证项，不强制换设备。

**证据**：`model/mlp` 内的 NumPy reference、梯度测试、PyTorch 训练脚本与训练/推理报告。通过后才进入本阶段 Decoder；已具备等价证据直接通过，不必重复训练。

### 6.2 Decoder 与 KV 计算语义

- PyTorch Tensor、dtype/device/stride、Autograd、`no_grad`/`inference_mode`、`eval`；复用 Gate B 的训练、梯度与 checkpoint，不把训练工程作为独立大项目。
- Embedding、Q/K/V、Attention、Causal Mask、MHA/MQA/GQA、RoPE、RMSNorm、SwiGLU、Decoder Block、LM Head、生成循环与 sampling。
- Prefill vs Decode；KV Cache 的 shape、增长规律与正确性；MLA 的 latent cache 仅建立参数化容量模型，MoE 仅理解 active/total parameters、routing 与负载偏斜。

**实验**：用 PyTorch 独立实现小型 Decoder 与 KV Cache（可使用 PyTorch 基础算子，不直接用现成 Transformer 替代核心实现）；用固定输入比较有/无 cache 的 logits，验证 causal mask、边界长度与 shape。跟踪 prefill-like 和 decode-like 时间线，形成 shape/FLOPs/bytes 表；Prefill 更常受计算约束、Decode 更常受访存或 launch 约束，实际以 shape、batch 与 profile 为准。Stage 4 复用该 Decoder 完成必修 tiny 模型训练，不要求完整预训练流水线。

### 6.3 Gate C（上半部分）｜模型计算语义

- [ ] 能独立实现 Decoder Block（Attention、Mask、Norm、MLP、Residual），验证 shape 与 causal mask。
- [ ] 实现有/无 KV Cache 的自回归生成循环，用固定权重、输入和确定性生成设置验证每步 logits 的数值一致性，并说明误差边界。
- [ ] 能推导 next-token prediction 的输入/标签 shift，解释训练目标与推理采样的区别；Stage 4 完成最小训练与 profile 后关闭 Gate C。

**Gate 3**

- [ ] Gate B 与 Gate C 上半部分通过，有可执行代码及测试。

- [ ] 能脱稿解释 Attention shape 与 Prefill/Decode 差异。
- [ ] KV-enabled generation 与无 KV reference 在预设误差内一致。
- [ ] 能推导普通 MHA/GQA/MQA 的 KV 容量，说明 MLA 为什么不能直接套该公式。
- [ ] 能解释 forward、autograd、eval/inference mode 的边界，并有至少一次故障复现。
- [ ] ✦ 能将一个真实小模型的模块 shape 与 GPU timeline 对齐。

**不做**：系统性传统 ML 重学、完整预训练/数据工程、复杂对齐训练与 Agent/RAG 项目。

## 7. Stage 4｜最小模型训练、模型兼容性与质量回归

**主问题**：如何从可解释的训练目标建立模型行为基线，确保后续量化、Kernel、Cache 和调度优化没有破坏模型行为？

**主项目：Model Regression Harness**（复用 Stage 3 Mini Decoder，不另开训练项目）

### 7.1 Gate C（下半部分）｜最小训练与模型行为验证

预计新增 10–20 h；使用 Stage 3 的 Decoder，在合成 token 序列或小型文本语料上完成教学级训练，目标是验证学习机制而不是训练可商用模型。

- [ ] 实现 next-token prediction 的输入/标签 shift、causal mask、padding/loss mask（适用时）；用一组人工构造样本检查标签与 mask 是否正确。
- [ ] 跑通 tiny Transformer 的训练、验证、checkpoint 和加载后生成；记录 train/validation loss，能在小批样本上验证模型可学习，解释泛化与过拟合，不要求固定准确率或生产级收敛。
- [ ] 复用 Gate B 的 AMP/失败诊断方法；至少复现一次标签错位、mask 错误或训练/验证模式错误，修复后重新验证。
- [ ] 使用相同模型和代表性 shape 分析训练/推理的计算图、时间与显存；标注参数、激活、梯度、optimizer state 与 KV 的差别，并保存至少一份 profiler 时间线（无 GPU 时注明替代证据与待验证项）。
- [ ] Gate C 上下半部分均通过；模型权重、输入、测试与复现命令可用。训练出的教学模型只用于语义验证，真实引擎实验另用固定版本的预训练小模型。

### 7.2 真实模型兼容性与质量回归

- 使用模型原生 Tokenizer 与固定 model/tokenizer revision；检查 special tokens、chat template、输入/输出长度、truncation、停止条件；了解 BPE 与模型词表一致性。
- 理解 next-token loss、mask、训练/评估区别；能解释 LoRA、QLoRA 的定位即可，只有岗位或具体优化实验需要时再做最小实操。
- 固定 20–80 条小型回归样例（长输出、中文/英文/代码、结构化输出、边界长度），采用固定 prompt、生成参数、输出上限、可复现 seed（不承诺所有 GPU 后端逐 bit 确定）。
- 检查原 Sidecar toy BPE 与真实 Tokenizer 的计数差异；将其明确标为近似准入或替换为模型原生计数。测试 UTF-8、特殊 token、极长请求、嵌入 NUL 等边界；不要假设不同 FFI 接口都能正确处理 NUL。

**Gate 4**

- [ ] Gate C 已完整通过，最小模型训练和推理验证具备可复现证据。

- [ ] 有可命令行执行的固定质量回归集、baseline 与版本记录。
- [ ] 能说明 logits/tensor 数值正确性与任务级质量评估不是一回事。
- [ ] 有 Tokenizer/模板不一致的失败案例与修复或限制说明。
- [ ] 为 Stage 5–9 建立可重复的报告输出。

**不做**：独立训练平台、完整微调项目、RAG/工具调用框架学习。原 v2.2 的完整训练模板与 LoRA 项目转为 Backlog，不作为主线 Gate；Gate B/C 的最小训练与验证不可省略。

## 8. Stage 5｜推理性能、KV 容量、低精度与 Roofline

**主问题**：真实推理瓶颈来自计算、权重/KV 访存、运行时，还是资源容量？

**主项目：Inference Benchmark Suite**

- TTFT、TPOT/ITL、输出 tokens/s、端到端 latency、queue、goodput、显存、质量；分清成功请求与失败/取消请求的统计口径。
- 普通 dense K/V 容量：`2 × layers × batch × sequence_length × kv_heads × head_dim × bytes_per_element`（未计 block rounding、metadata、allocator、分片与其他 buffer）。MLA 按实际 latent representation 建立模型；不把公式套用所有架构。
- 权重/激活/KV 量化分别看待；FP16/BF16 baseline、INT4 weight-only 或其他硬件支持路径；FP8、KV quantization 按支持情况选择。不要以显存减少直接推断延迟改善。
- 用本机实测可达带宽和计算性能建立 Roofline；分别分析 Prefill 与 Decode 的代表性 shape。MoE 的 EP/All-to-All 放在系统侧理解，不训练 MoE。

**必做实验**：

1. KV 容量预测 vs 实际显存/引擎 block 指标：改变上下文与并发，解释差额与预分配。
2. 选择小模型与可运行引擎，建立 FP16/BF16 + 至少一种支持的低精度路径；比较 TTFT/TPOT/显存/质量。若 KV 量化不支持，写明未实测并保留容量分析，不换硬件强行通关。
3. 选择 6–12 个代表性 workload slice（输入/输出长度、并发、精度、冷/热状态），不是全笛卡尔积。
4. 用 memcpy/矩阵运算等微基准、算子 profile 和 bytes/FLOPs 估算计算或带宽上界；若主要受 launch/sync 影响，明确 Roofline 不能单独解释全部时间。

**Gate 5**

- [ ] 能从配置推导 KV 增量、对照真实容量并解释理论差额。
- [ ] 有固定工作负载与推理指标，至少一项低精度对照通过五维门禁。
- [ ] 能用 profile 和 Roofline 判断一个热点，并说明结论的 shape/硬件边界。
- [ ] 能说明 MLA、MoE、FP8、KV quantization 的系统影响；不要求每项实操。
- [ ] ✦ 估算热点优化可带来的端到端收益上限，并用实测检查。

## 9. Stage 6｜真实推理引擎、调度与 GPU-aware Admission

**主问题**：如何在并发请求下把资源治理与 GPU 内部调度连接起来，而不是用外围组件掩盖后端瓶颈？

**主项目：GPU-aware Inference Platform v2（复用 Sidecar）**

### 9.1 现有项目起点与改造边界

- Gateway：已有 REST/gRPC/SSE、Trace、HPA；40 VU 实验验证扩容机制，但不能视为满足 SLO。
- Sidecar：已有 QPS micro-batch、NVML 迟滞保护与 FFI。仓库记录 501→66 HTTP flush、NVML 采样 sub-ms；这不是 GPU token throughput 改善的证据。
- 原 batching A/B 出现明显超时、成功率差异和运行顺序干扰；toy BPE 不等于模型 Tokenizer；全局关停 deadline、取消即时出队仍需按实际源码状态验证。先复现/登记，再决定是否修复；不假设仓库未来状态不变。

### 9.2 核心学习与实验

- 主引擎选 vLLM（版本固定）；阅读 scheduler / KV manager / model runner 的代表路径。SGLang 同模型轻量对照是增强项，不开第二套源码课程。
- Token budget、已计算 token/待计算 token、Continuous Batching、chunked prefill、KV block allocator、prefix reuse/eviction、Paged KV 与 Radix Prefix Index 层次区别。
- 使用模型兼容 Tokenizer；根据 token 与 KV 容量建立准入或保守估算，区分 NVML 全局显存信号和引擎实际可用 block。不要强制在引擎外叠加固定聚合等待。
- 路径：直连引擎 baseline → 现有 proxy passthrough → 资源感知准入；比较流式 TTFT/ITL、成功吞吐、goodput、拒绝率、queue time、P99。验证取消/超时传播与 bounded queue/inflight；优先避免已取消请求占据稀缺资源。
- 固定请求到达率和输入输出分布；区分 open-loop/closed-loop，记录过载时的失败与拒绝。选择不同上下文和前缀共享比例；分析 P/D interference 与 KV transfer 的代价，不急于部署拆分架构。
- 做两种负载策略对照或一个主要优化 + 一个负面对照；以固定模型质量、吞吐/延迟/成本和故障恢复评估。

**Gate 6**

- [ ] 真实引擎在本机可复现运行，输出固定 baseline；可由 Docker 或明确环境脚本启动。
- [ ] 能追踪一次请求到 engine scheduler/KV state，说明外部准入与内部调度的职责边界。
- [ ] 至少一项准入/调度实验同时报告成功吞吐、goodput、P99、拒绝/错误和负载分布。
- [ ] 能说明为什么原微批减少 HTTP 调用但不能证明 GPU 加速。
- [ ] 有一次取消/超时/过载故障演练及边界说明；不宣称未经验证的全局 deadline 已修复。
- [ ] ✦ 一次 SGLang 对照或真实 Prefix Cache/Chunked Prefill 的实验。

**不做**：重造完整推理引擎、重复建 Gateway、K8s 深度专题、Service Mesh、盲目堆 Redis/Kafka 等组件。

## 10. Stage 7｜Kernel、Compiler 与 Graph Runtime（核心深化）

**主问题**：一个真实推理热点慢在框架、编译、launch/runtime，还是 Kernel 本体？

**主项目：Kernel & Runtime Lab**

**基线组合**：PyTorch Eager → `torch.compile`/Inductor（适用时）→ Triton → CUDA C++。选择 cuBLAS/官方 fused 实现等相关成熟 baseline。CUDA Graph on/off 作为正交实验；不将其误作编译链的固定一步。

- Compiler/Runtime：graph capture、Dynamo/Inductor 定位、graph break、dynamic shapes、compile/cache 开销、fusion、generated kernel 检查、CUDA Graph replay 兼容性和内存代价。
- Triton：program instance、block、mask、pointer arithmetic、reduction、autotune 基础；CUDA：coalescing、shared memory、bank conflict、warp shuffle、sync、register/occupancy、算术强度、pipeline 基础。
- Tensor Core/WMMA/MMA：理解低精度矩阵块、布局和数据复用；可运行一个 CUTLASS/CuTe 官方示例作为增强，不系统深入 DSL 或汇编。
- 只围绕选定热点跟踪 vLLM scheduler output → KV block state → Model Runner → compile/graph → attention backend 或 generated kernel。

### 10.1 实验梯度

1. 选 RMSNorm、Softmax、RoPE、Reduce 中 **一个**做完整实现与测量；第二个是增强项。每个完整实验保留 reference、测试、多 shape、绝对/相对误差、P50/P95、有效带宽、profile 与失败优化。
2. 在支持的固定 workload 比较 CUDA Graph on/off，区分 CPU launch/dispatch 与 GPU execution；编译 cold-start 与 steady-state 分开。
3. 根据 Stage 5/6 已观察热点，选 W4A16 GEMV、简化 Decode attention 或支持的低精度 GEMM 之一进行中等复杂度实验（可以分析并改造成熟实现，不要求完整重写）。评估 scale/访存/算子融合/shape 效应。
4. 将微基准结果与真实引擎 profile 关联；如果优化未命中端到端瓶颈，给出收益上限和停止优化的依据。

**Gate 7**

- [ ] 至少一个算子有 Eager、适用的 compile、Triton、CUDA 或等价实现对照和可信正确性结果。
- [ ] 能解释显存带宽、同步、occupancy 与 register 的关系，不以 occupancy 最大化为目标。
- [ ] 能用时间线拆开编译、runtime/launch 与 Kernel；记录 CUDA Graph 兼容与不兼容条件。
- [ ] 完成一个推理相关热点的深入报告或可复现改造；不要求必然超过成熟库。
- [ ] 有一次失败优化与根因证据，有可供他人审查的 benchmark/test/repro。
- [ ] ✦ 第二个算子、实际引擎集成、可提交开源 PR 三选一。

**不做**：手写完整 FlashAttention、深挖 LLVM/MLIR 全栈、PTX/SASS 专项、无目标通读引擎、为了漂亮数字优化不相关 shape。

## 11. Stage 8｜Linux I/O、PCIe 与 KV 分层数据通路

**主问题**：数据穿过 CPU、GPU 和内存层级时，什么时候 offload 能增加容量，什么时候反而损害性能？

**主项目：KV Data Path Lab + Runbook**

- 复用 Stage 1–2 的虚拟内存、Cache、NUMA、PCIe/DMA、Pinned Memory；补充 socket、TCP/UDS、用户态/内核态、buffer/copy、非阻塞 I/O 与 `epoll`。`io_uring` 只在具体 I/O 瓶颈需要时比较，不系统钻研内核。
- GPU resident KV、CPU pinned DRAM、外部存储 tier 的角色；allocation、copy、prefetch、eviction、backpressure 与可用容量的权衡。
- 用可控 tensor/byte buffer 模拟 KV pages，在 GPU↔CPU 间测试同步/异步搬运；改变 page size、prefetch distance、并发 copy，观测带宽、等待时间和实际 overlap。支持时加入真实引擎 offload 对照。
- 对比一次普通 socket/UDS 或不同 buffer/copy 策略，记录 CPU、数据量、P50/P99；不另外建立大型高性能网络项目。
- Runbook：将请求长度、Tokenizer、版本、量化、queue、KV、GPU 时间线、PCIe/网络、硬件异常信号（如适用的 XID/ECC/throttle）串成假设树，做一次故障演练。至少覆盖性能问题；质量问题复用 Stage 4 回归集。

**Gate 8**

- [ ] 能画出实际数据路径，标注内存层级、同步点和数据搬运。
- [ ] 有 GPU↔CPU KV page 搬运基准与一组 prefetch/overlap 对照。
- [ ] 能解释容量增加与 transfer latency 的权衡，区分模拟与真实引擎结果。
- [ ] 有一份可执行的全链路性能 Runbook 与一次故障复现。
- [ ] ✦ 完成真实 engine offload 或更深入的 NUMA/I/O 实验（按设备条件选择一个）。

**不做**：RDMA/GPUDirect 实操、完整 Linux 协议栈、生产级分布式缓存、独立 SRE 监控体系。

## 12. Stage 9｜分布式推理与跨设备通信（条件化）

**主问题**：当计算和 KV 分布到多个 worker 后，通信与数据布局怎样影响尾延迟？

**主项目：Controlled KV / P-D Simulator**

- 理解 GPU topology、PCIe/NVLink、NCCL/RCCL、TP/DP/PP、All-Reduce、EP 与 All-to-All；理解跨卡分片与通信/计算 overlap。无需单独实现通信库。
- 用单机多进程 + shared memory/UDS 或离散事件模拟，配置带宽、延迟、命中率、队列与 KV 容量。覆盖高命中低延迟、低命中低带宽、长 Prefill interference、transfer/prefetch overlap 四类场景。
- 输出模拟 TTFT/TPOT/P99、吞吐、cache hit、transfer bytes/time、队列等待与**模拟的** GPU idle（不能写为真实 GPU utilization）。
- P/D 分离的目标是隔离资源与改善 SLO，不保证提高吞吐。记录 KV 传输、资源碎片化、数据布局和失败恢复成本。
- 有真实多 GPU 时，做 NCCL 小基准或单机 P/D 联调之一；有足够资源和明确 EP 需求时再扩展 MoE。单卡不影响基线通过。

**Gate 9**

- [ ] 能说明 TP/EP 的通信模式、拓扑对延迟和带宽的影响。
- [ ] 有可复现 simulator 与至少四类代表性对照，明确模型假设。
- [ ] 能区分 KV capacity、placement、reuse、transfer，解释何时 P/D 拆分得不偿失。
- [ ] 输出未验证事项清单，模拟不能替代实际多卡/跨机性能结论。
- [ ] ✦ 真实多卡通信或 P/D 实验与模型趋势对照；资源不足不阻塞。

如果明确选择 Compiler/Runtime 分支，Stage 9 只完成基线并停止扩张；如果选择数据中心分支，再把通信与数据通路提升为主项目。

## 13. Stage 10｜作品集、开源与职业决策

**主问题**：怎样把可迁移的底层能力变成可信、可审查的职业证据？

阶段 1 起每次 Gate 都输出 README、测试、原始数据、失败记录和技术讲解；Stage 10 只收敛，不新增课程。

| 最终作品 | 证明的能力 |
|---|---|
| Tensor & Memory Performance Lab | C++、CPU/GPU 内存、体系结构、CUDA 执行、Profiling |
| Hardware-aware Inference Platform | 模型语义/质量回归、KV、低精度、调度、准入、可观测性与 SLO |
| Kernel & Data Path Lab | Runtime/Compiler/Kernel 分层归因、GPU 优化、KV 搬运与通信权衡 |

**Gate 10**

- [ ] 三个作品均有最小运行入口、硬件版本、Baseline、原始结果、测试、局限与复现步骤。
- [ ] 至少有一个可信失败优化、一个端到端排错案例、一个真实 GPU hotspot 分析。
- [ ] 至少有一个可提交开源的 Issue/测试/Benchmark/PR；是否合并由外部维护者决定，不把合并设成硬门槛。
- [ ] 每个核心项目可做 3 分钟概述与 10 分钟技术深挖；简历不声称尚未实测的优化成果。
- [ ] 基于生产机会、兴趣和证据，选择一个未来 6–12 个月专业化问题。

开源贡献建议顺序：复现问题 → 文档/benchmark 修复 → 正确性测试 → 小型性能 PR → 核心路径改造。提交前固定版本与最小复现，遵守许可证和项目贡献规范。

## 14. 2029–2030 专业化决策（不提前展开课表）

| 分支 | 选择信号 | 进入后的专业能力（按项目逐步展开） | 资源约束 |
|---|---|---|---|
| A · GPU Runtime / Kernel / AI Compiler | 喜欢 shape、访存、低精度、图优化；能读 profiler 并反复改进局部计算 | CUDA/Triton、Tensor Core、CUTLASS、图与算子优化、LLVM/MLIR（需要时）、硬件 backend 适配 | 目标芯片、编译器/Runtime 工具链、代表性模型 |
| B · AI 数据中心系统 | 喜欢调度、网络、存储与资源利用；愿意追踪端到端 P99 和通信 | Linux/C++、NUMA、RDMA/RoCE/IB、NCCL、GPU topology、KV 数据面、容错与多租户 | 真实多卡/多机与网络资源，生产问题优先 |
| C · 端侧异构计算 | 喜欢有限功耗、延迟、内存与实时约束；有车载/机器人/边缘团队机会 | ARM、Embedded Linux、NPU SDK、推理 Runtime、模型部署、硬件适配、实时性与功耗测量 | 目标开发板、芯片 SDK、实际业务负载 |

决策不必等到 2029：如果已具备共同基础且工作出现明确深入机会，可以提前进入专业分支；若基础尚未完成，先补与生产问题直接相关的最小知识。每 6 个月只复核一次长期方向，不因热点每天改变计划。

**选择门槛**：有真实或可复现的问题、有足够实验条件、有可指导/可评审的技术资源、有兴趣连续投入至少一个项目周期。若缺乏条件，先继续共同主线，不同时尝试三条路线。国产 NPU/其他加速器可在 A 或 C 内作为硬件适配任务，不单独建立第四路线。多模态只在真实推理 workload 需要时纳入，不作为额外主线。

## 15. Gate Review 与五维质量门禁

### 15.1 统一退出规则

触发：MVP 完成；达到该阶段预计工作量上限；或连续两周只有阅读没有可运行产出。最低门槛是该阶段所有基线任务已满足，或者对硬件/权限限制明确写出替代证据与未验证项。Gate A/B/C 属于必修能力门禁，可用既有等价证据通过，不能因学历或观看课程直接豁免；缺少 GPU 可替代硬件测量，但不能跳过数学、梯度、最小模型训练与正确性验证。✦ 增强项不是进入下一阶段的必备条件。

- **Pass**：基线达成，记录结论、复现和边界，进入下一阶段。
- **Extend**：存在关键缺口，停止新阅读，缩小实验矩阵，设定一个补证据任务。
- **Downgrade**：持续无产出或资源不足，削减增强项或替换为最小 MVP；正确性与可复现不可删减。

每个阶段最多一个增强实验，不超过该阶段实际学习投入的约 20%（建议上限，而非必须用完）。通过后再进入新问题。

### 15.2 五维门禁

从 Stage 5 起，所有量化/Kernel/调度/Cache/引擎优化必须同时回答以下问题。Stage 1–4 已经要求正确性、性能（适用时）与稳定性基线，但没有模型级质量或服务成本的实验可以标记 N/A 并解释原因。

| 门禁 | 最低证据 |
|---|---|
| 正确性 | 可信 Reference、shape 边界、绝对/相对误差、异常输入；误差阈值预先定义 |
| 质量 | 固定任务回归集、生成参数和模型版本；量化/引擎切换不得只比较速度 |
| 性能 | 同负载同硬件、重复测量、warm-up、分位数、有效吞吐与失败比例 |
| 成本 | 单位有效 token 或满足 SLO 的请求成本、资源占用、额外硬件/内存/维护代价；没有实际价格用明确假设，不虚构成本 |
| 稳定性 | OOM、取消/超时、队列、异常输入、恢复/回退测试；有已知限制 |

通过门禁不等于所有指标必须改善：允许有可解释的 trade-off，但必须在预定义阈值与目标范围内，并明确不推荐条件。

### 15.3 Gate Review 模板

```markdown
---
tags: [gate-review]
stage: Stage N
status: pending
date: YYYY-MM-DD
---
# Stage N Gate Review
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

## 16. 统一实验与性能指标规范

每次实验遵循：提出问题 → 设假设 → 选择 baseline → 验证正确性 → 控制变量 → Profile → 重复复验 → 记录结论。避免同时改变引擎版本、精度、并发与请求长度。对于 A/B 中残留队列、热状态、模型初始化、频率/功耗等干扰因素，重置状态、交替运行或记录不确定性。

**环境元数据**：CPU、内存、NUMA、GPU 型号及显存、驱动、OS/内核、CUDA/PyTorch/Triton/引擎版本、commit、编译 flags、shape、dtype、seed、warm-up、重复次数、batch、输入/输出长度、到达方式、并发、prefix share。涉及跨设备时记录 topology/transport；涉及编译与图时记录 compile config、graph mode、cold-start/steady-state。

| 指标 | 统一口径 |
|---|---|
| TTFT | 请求开始至首输出 token；说明测量位置与流式传输开销 |
| ITL | 相邻输出 token 的时间间隔分布；与 TPOT 分开报告 |
| TPOT | 单请求首 token 后平均每 token 时间，通常 `(E2E - TTFT)/(output_tokens - 1)`；单 token 请求不适用，明确聚合方式 |
| Throughput | 单位时间完成的请求或输出 token；注明是否只统计成功请求 |
| Goodput | 满足预先定义 SLO 的成功请求数或 token 数 / 时间；明确分母与阈值 |
| P99 | 指标的第 99 百分位；样本不足或仅统计成功请求时注明局限 |
| GPU Event / Wall time | 前者度量特定 GPU 时间范围；后者含 CPU、同步及测量边界内的搬运/排队 |
| Effective bandwidth | 按算法实际或明确估算的 bytes / time；不能直接等同于硬件实际 DRAM traffic |
| KV transfer | 实际/模拟的传输字节、时间、等待与 overlap 分开记录 |

**报告结论句式**：在指定硬件、版本、shape 和负载下，方案 A 相比 baseline 的指标 X 变化为 Y；证据表明可能由 Z 引起；条件 C 改变后结论可能不成立。观察不到因果关系时只描述相关性，不强行写根因。

## 17. 第一份工作与长期积累如何结合

短期继续使用 Infra CV 作为主版本；Cloud 和 Go 后端版本保留为不同岗位选择。不等待完成共同主线才开始求职。第一份工作优先看真实系统问题与成长环境，而不是 JD 中 AI/芯片字样或岗位名称。

面试/Offer 比较关注：是否接触真实 GPU/NPU 或高性能系统；是否可修改引擎/Runtime/调度/数据面而非只做 API；是否有 mentor、profiling、测试和生产数据；能否承担逐渐加深的模块责任；薪酬、城市、稳定性与工作强度是否可接受。技术机会只是综合择业的一部分。

入职后将实际问题映射到当前 Stage。例如 GPU 过载映射 S5–6；低利用率/launch overhead 映射 S2/S7；CPU–GPU 搬运或多机瓶颈映射 S8–9。工作需要可临时按需补课，但个人项目仍维持一个主问题。不要将生产数据、公司代码、内部架构未经授权公开到 GitHub。

## 18. 现在开始：前 4 周最小启动计划

默认从 Stage 1 开始，依据实际基线评估跳过已经掌握的任务；以下是每周约 6–8 小时的参考，非固定 deadline。

### Week 1｜建立工程与测量基线

- [ ] 核对本机 CPU、OS、GPU、驱动、显存、CUDA/编译器环境（不假定仍有原 RTX 4060）。
- [ ] 创建实验仓库、CMake、测试和报告目录，将 Stage 1 的 CMake 目标设为 cxx_std_20，编译运行使用 std::span 的最小测试并记录命令。
- [ ] 完成一个 `vector`/RAII Buffer 示例；使用 sanitizer 检测一个故意制造的越界或生命周期问题（仅在测试中）。
- [ ] 做 Stage 1 基线自评，尝试 Gate A 数学自测，列出已掌握项与唯一下一问题；缺口只在当前阶段按需补齐。

### Week 2｜Stride 与 Cache

- [ ] 实现连续/跨步数组遍历，固定计算量；避免编译器把无用计算消除。
- [ ] 设置不同 working set，运行多次，记录时间、可用 perf counters 与原始 CSV。
- [ ] 输出一张曲线和一个关于局部性的解释，标注没有验证的 Cache 细节。

### Week 3｜矩阵乘法与数据复用

- [ ] 实现朴素与改变循环顺序的矩阵乘法，先与可信 reference 比较。
- [ ] 比较不同矩阵规模与优化 flags；检查生成汇编或向量化报告。
- [ ] 写一次失败或无明显收益的优化复盘。

### Week 4｜数值稳定性与阶段复核

- [ ] 实现并验证 Stable Softmax；构造极端输入与 dtype 对照。
- [ ] 比较 contiguous/non-contiguous tensor 的行为与数据拷贝。
- [ ] 完成第一份报告，核对 Gate A 与 Gate 1；尚未达标就继续 Stage 1，不强制切换 CUDA。

**第一个提交的完成定义**：一个可以编译、运行、重复测量的 C++ 内存访问实验，附 README、原始数据和结论；不等待完整 Monorepo 架构或所有理论学完。

## 19. Obsidian 进度与实验模板

顶部 YAML 的 `current_stage`、`current_project`、`progress` 由实际完成情况手动维护。`progress: null` 表示当前实际完成度未知，不是零。进度不要按阅读页数计算。

```dataview
TASK
FROM ""
WHERE file.path = this.file.path
GROUP BY section
```

实验笔记 frontmatter：

```yaml
tags: [experiment]
stage: Stage 1
status: planned
date: YYYY-MM-DD
hours: 0
```

```dataview
TABLE stage AS 阶段, status AS 状态, hours AS 工时, date AS 日期
FROM #experiment
SORT date DESC
```

每周复盘笔记模板：

```markdown
# Week YYYY-Wxx
- 当前 Stage：
- 唯一主问题：
- 计划/实际学习小时：
- 产出 commit / 复现命令：
- 最关键结果与原始数据：
- 最大不确定性：
- 下周唯一任务：
- Backlog（本周不做）：
```

## 20. 按阶段使用的参考资源

以下链接为学习入口；部分沿用 v2.2，未在本次文档修订中逐条核验当前版本及链接状态。开始对应实验时，以实际软件版本的官方文档为准。

| 阶段 | 主要资源 | 使用边界 |
|---|---|---|
| 1 | CSAPP；[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)；Computer Organization and Design；[cppreference](https://en.cppreference.com/) | 只读与内存、编译、生命周期和当前实验有关的部分 |
| 2 | PMPP；[CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-c-programming-guide/)；[Nsight Systems](https://docs.nvidia.com/nsight-systems/)；[Nsight Compute](https://docs.nvidia.com/nsight-compute/) | 实验驱动，不通读全部 CUDA API |
| 3–4 | [PyTorch Tutorials](https://pytorch.org/tutorials/)；[Stanford CS336](https://stanford-cs336.github.io/spring2025/)；模型官方配置与 tokenizer | 先完成 NumPy MLP / Autograd / PyTorch 最小训练，再使用 Transformer、KV 和质量回归资料；可参考 CS231n 的反向传播笔记，不补完整训练课程 |
| 5–6 | [vLLM docs](https://docs.vllm.ai/)；[SGLang docs](https://docs.sglang.ai/)；[torchao docs](https://docs.pytorch.org/ao/stable/) | Scheduler、KV、低精度与实际引擎指标；以安装版本为准 |
| 7 | [Triton tutorials](https://triton-lang.org/main/getting-started/tutorials/index.html)；[PyTorch compiler](https://docs.pytorch.org/docs/stable/torch.compiler.html)；[CUTLASS](https://github.com/NVIDIA/cutlass) | 一个热点、一套 baseline；CUTLASS 先示例，MLIR 按专业需求 |
| 8–9 | Linux man pages；[NCCL docs](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/)；vLLM/SGLang 的 offload、P/D 与 transport 文档 | 单机数据通路先行，真实多设备条件化 |
| 专业化 | [MLIR](https://mlir.llvm.org/) 或 NCCL/RDMA 相关官方资料或目标 NPU/ARM SDK | 三选一，获得具体问题与资源后才展开 |

技术方法不依赖固定版本：不要记忆某种精度一定最快、某种 Graph 模式一定开启、某引擎调度必须采用固定结构。每次实验都记录实际版本、硬件与适用范围。

---

## 最终验收（2030 方向性目标）

面对一个 AI 或其他异构计算系统的延迟、吞吐、内存或资源成本问题，能够独立理解模型训练目标、计算图、数值正确性与质量约束，从 workload 与计算语义出发，沿软件调度、图执行、Runtime、Kernel、内存层级、PCIe/互联逐层缩小假设，用正确性测试、真实测量和资源约束支撑决策；在选定的 A/B/C 分支内具有可独立承担具体技术模块的深度，并能清楚说明尚未覆盖的边界。

> [!important] 执行优先级
> 未来方向保持开放，当前任务保持狭窄。先完成一个底层实验，再进入下一层。不要为了获得一份更完美的路线图而延迟开始。
