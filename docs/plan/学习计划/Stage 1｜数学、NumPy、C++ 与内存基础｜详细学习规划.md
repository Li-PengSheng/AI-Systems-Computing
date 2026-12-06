---
title: Stage 1｜数学、NumPy、C++ 与内存基础｜详细学习规划
aliases:
  - Stage 1 数学 NumPy C++ 内存
  - Tensor Memory Lab 学习计划
  - 推理系统基础阶段
created: 2026-08-07
updated: 2026-11-30
status: active
type: learning-stage
stage: Stage 1
stage_order: 1
roadmap: "[[AI计算系统与软硬件协同优化路线图_v3.1_Obsidian]]"
learning_method: "[[用 AI 做刻意练习：从「帮我做」到「逼我想」]]"
current_project: Tensor & Memory Performance Lab（CPU 部分）
progress: null
roadmap_version: "3.1"
revision: "2026-11-30 alignment"
priority: highest
target_role:
  - AI Systems & Heterogeneous Computing Engineer
tags:
  - llm-inference-roadmap
  - stage-1
  - mathematics
  - numpy
  - cpp
  - memory
  - performance-engineering
  - deliberate-practice
  - experiment
cssclasses:
  - roadmap
  - learning-stage
---

# Stage 1｜数学、NumPy、C++ 与内存基础

> [!abstract] 阶段定位
> 本阶段不是“补完所有数学”或“系统学完 C++”，而是围绕一个主问题建立后续推理性能工程需要的共同基础：
>
> **一个张量如何表示在内存中，数值如何计算，访问方式为什么会影响正确性与性能？**
>
> 阶段结束时，你需要能够从数学表达、NumPy 数组、C++ 对象和 CPU 内存层级四个视角解释同一个计算问题，并能用实验而不是直觉证明结论。

> [!important] 推进规则
> 本阶段不以周数、课程进度或笔记数量作为完成标准。只有当 [[#17. Stage 1 Gate Review]] 通过后，才进入 [[Stage 2｜GPU 体系结构、CUDA Runtime 与基础 Kernel｜详细学习规划]]。

## 0. v3.1 同步说明与执行契约（2026-11-30）

> [!important] 版本同步
> 本文件按 v3.1 路线图校准。先进行基线评估，已掌握的内容可提交等价独立证据。基线评估前进度记为 null，之后按已验证的证据更新。

**本次更新重点**：

1. **范围**：复用实验 A/B/C，补齐 RAII 二维缓冲和矩阵乘对照。实验 D 保持可选。
2. **数值范围补齐**：Stage 1 对 FP32/FP16/BF16 的目标是理解表示和误差；实作 FP32 vs FP16、Stable Sigmoid、Stable Softmax 和 Log-Sum-Exp，不提前进入推理量化评估。
3. **证据优先**：每个性能结论必须带环境、版本、Shape、数据类型、Warm-up、重复次数、原始样本、对照组和不适用边界；先正确性，再计时。
4. **项目闭环**：每次实验先闭卷预测，再实施单变量验证，保存一次失败或反直觉观察，最后写下修正后的机制解释。
5. **Gate 标准**：Gate A 是必修子门禁。✦ 项用于增强证据。可提交等价测量，并标明未验证项。

### 0.1 一次 Session 的刻意练习协议

按 [[#5.3 单次学习 Session 模板]] 执行，AI 提问与复验方式见 [[#15.2 每个知识点的 AI 使用循环]]。

### 0.2 三层完成信号

- **知识掌握**：能不看资料解释机制、推导小 Shape/公式，并应对反例。
- **工程验证**：有命令行运行入口、Reference 测试、重复测量、原始数据、失败实验与一键复现说明。
- **边界表达**：3 分钟解释问题、实验、结论和不成立条件；识别缺少的测量证据，不用性能直觉代替测量。

---

## 1. 阶段目标

完成本阶段后，应当能够：

1. 看懂后续 ML、Transformer 和性能工程中常见的向量、矩阵、梯度、概率和信息论表达；
2. 独立实现 Stable Softmax、Cross-Entropy、Log-Sum-Exp、数值梯度和最小梯度下降；
3. 熟练处理 NumPy 的 Shape、Broadcasting、Reduction、View、Copy、Stride 和 Contiguous；
4. 解释向量化为什么通常比 Python 循环快，并用数据验证；
5. 使用 C++ 管理数组和资源生命周期，理解 RAII、引用、Move、智能指针和错误处理；
6. 解释 Cache Line、局部性、Cache Miss、Page、虚拟内存和 NUMA 的基本作用；
7. 使用 `perf`、计时器和内存检查工具完成最小性能实验；
8. 形成一个可运行、可复现、可验证、可诊断、可展示的 **Tensor & Memory Performance Lab（CPU 部分）**；
9. 使用 AI 做主动回忆、苏格拉底追问、挑错、迁移和交叉练习，而不是让 AI 替代思考。

## 2. 唯一主问题与阶段边界

### 2.1 唯一主问题

> [!question] Stage 1 主问题
> 一个张量在数学上是什么、在 NumPy 和 C++ 中如何表示、在 CPU 内存中如何存放，以及数值精度和访问模式为什么会改变结果与性能？

整个阶段的知识与实验都必须能够帮助回答这个问题。无法直接服务这个问题的内容，进入 Backlog，不立即展开。

### 2.2 本阶段必须深入

- 向量、矩阵、张量和 Shape；
- 点积、矩阵乘法和线性变换直觉；
- 导数、偏导数、梯度、链式法则和梯度下降；
- 期望、方差、极大似然、Entropy、Cross-Entropy、KL Divergence 的工程直觉；
- 浮点数、Overflow、Underflow、Stable Softmax、Log-Sum-Exp；
- NumPy Broadcasting、Reduction、Vectorization、View/Copy、Stride、Contiguous；
- C++ 编译、对象生命周期、RAII、容器、Move、智能指针、CMake 与测试；
- CPU Cache、局部性、Cache Line、虚拟内存、Page、NUMA；
- Benchmark、单变量实验、Warm-up、重复测量、失败实验。

### 2.3 了解即可

- SIMD 的基本定位；
- TLB 的作用；
- Page Fault 的基本分类；
- DMA 与虚拟地址、物理页、Pinned Memory 的关系；
- `mmap`、`mlock` 的用途；
- 编译器优化级别和自动向量化的基本概念。

### 2.4 当前不投入

- 测度论、泛函分析、高阶数值分析；
- SVD、特征分解的严格证明；
- C++ 模板元编程、复杂元编程库；
- 完整操作系统源码；
- 深入汇编优化；
- CUDA、GPU Kernel、vLLM、RDMA、DPU；
- 与主项目无关的大型 C++ 项目。

---

## 3. 前置条件与环境准备

### 3.1 进入条件

- [ ] 能使用 Python 编写函数、循环和简单类；
- [ ] 能使用命令行创建虚拟环境并运行脚本；
- [ ] 知道列表、字典和数组的基本区别；
- [ ] 能使用 Git 完成 `clone`、`add`、`commit` 和分支操作；
- [ ] 有一台可运行 Python 和 C++ 的 Linux 环境；Windows 用户建议使用 WSL2；
- [ ] 不要求已有 C++、体系结构或高等数学基础。

### 3.2 推荐工具

| 类别 | 推荐工具 | 本阶段用途 |
|---|---|---|
| Python | Python、NumPy、pytest | 数学实现、数组实验、测试 |
| 可视化 | Matplotlib | 曲线、误差和性能图 |
| C++ | C++20 编译器、CMake | C++ 实验与构建 |
| 测试 | Catch2 / GoogleTest / 自建最小测试 | 正确性与回归测试 |
| 性能 | `time`、`perf`、`hyperfine`（可选） | 计时和硬件计数器 |
| 内存 | Valgrind / AddressSanitizer | 泄漏与越界诊断 |
| 记录 | Obsidian、Git、CSV/JSON | 学习笔记与原始实验数据 |

> [!note] 版本原则
> Python、NumPy、编译器和工具的具体 API 以学习当月的官方文档为准。路线固定的是原理、实验方法和验收标准，不固定短期版本细节。

### 3.3 环境基线任务

2026-11-30 只读检查：Windows 会话识别到 RTX 4060（驱动 610.60），常用 C++ 编译器、CMake、GDB 与 NVCC 未在当前 PATH 中找到，WSL 查询返回权限拒绝。启动时在实际学习环境复查版本并运行多文件 C++20/CTest 冒烟测试。

建立 `environment.md` 或自动生成的环境报告，至少记录：

- [ ] 操作系统和内核版本；
- [ ] CPU 型号、核心数、线程数；
- [ ] L1/L2/L3 Cache 信息；
- [ ] 内存容量和 NUMA 节点；
- [ ] Python、NumPy、编译器和 CMake 版本；
- [ ] 编译参数；
- [ ] CPU 频率调节状态；
- [ ] 是否在虚拟机、容器或 WSL 中运行；
- [ ] Git Commit Hash；
- [ ] 一条可重新生成环境信息的命令。

---

## 4. 知识依赖图

```mermaid
flowchart TD
    E[环境与实验基线] --> M1[向量·矩阵·张量]
    M1 --> M2[导数·梯度·链式法则]
    M2 --> M3[概率·损失·信息论]
    M3 --> N1[浮点数与数值稳定性]

    M1 --> A1[NumPy Shape 与 Broadcasting]
    A1 --> A2[Vectorization·View·Copy·Stride]
    N1 --> A2

    E --> C1[C++ 编译·值语义·引用]
    C1 --> C2[RAII·容器·Move·智能指针]
    C2 --> C3[CMake·测试·错误处理]

    A2 --> H1[Cache·局部性·Cache Line]
    C2 --> H1
    H1 --> H2[虚拟内存·Page·NUMA]

    N1 --> P[Tensor & Memory Performance Lab（CPU 部分）]
    A2 --> P
    C3 --> P
    H2 --> P
    P --> G[Stage 1 Gate Review]
```

---

## 5. 建议执行方式

### 5.1 工作量参考

Modern C++ 核心语言约 **15–25 h**，构建与诊断工具约 **5–10 h**，均计入原有 **85–130 h**。同一段调试、编译或实验只记一次；按 Gate 1 缺口调整。先闭卷解释并独立完成对应测试，有等价证据即可跳过讲义与练习。

> [!info] 仅作心理基线
> 本阶段通常相当于约 **85～130 小时**的高质量工作量，但不是期限。基础较好可以更快，实验和 C++ 基础薄弱可能更久。不要为了匹配小时数而延长，也不要为了赶进度而跳过证据。

### 5.2 每周节奏参考

以每周 6～8 小时为例：

| 工作类型 | 占比 | 说明 |
|---|---:|---|
| 主项目代码与实验 | 45%～55% | 优先保证可运行产出 |
| 原理学习 | 20%～25% | 只学当前实验需要的内容 |
| AI 刻意练习与自测 | 10%～15% | 主动回忆、追问、迁移、交叉练习 |
| 报告、测试与复盘 | 15%～20% | 保存证据、修正结论、更新 README |

### 5.3 单次学习 Session 模板

每次建议 60～120 分钟：

1. **闭卷回忆 5～10 分钟**：写出上次核心结论；
2. **提出一个问题**：本次只回答一个具体问题；
3. **补齐最少知识**：阅读教材或官方文档；
4. **写最小代码**：不先追求抽象和优雅；
5. **建立 Baseline**：先验证正确性，再计时；
6. **做一个单变量实验**；
7. **让 AI 挑错和追问**；
8. **写结论与边界**；
9. **登记下一次复习时间**。

---

### 5.4 前四周启动安排

沿用[[AI计算系统与软硬件协同优化路线图_v3.1_Obsidian#18. 现在开始：前 4 周最小启动计划|路线图的四周启动计划]]。每周只推进一个主要问题。表中任务复用下方模块的勾选项，证据记录一次。四周后根据 Gate 1 继续补齐。

| 周 | 必修 | ✦ 高质量完成项 | 可选扩展 |
|---|---|---|---|
| 1 | C++ 基础、CMake/CTest 多文件冒烟测试、`vector` RAII Buffer、Gate A 闭卷自测 | ASan 定位后将修复写成回归测试；最迟 Gate 前完成一次隔离故障与诊断 | 用 GDB 展示同一问题的调用栈 |
| 2 | Copy/Move、View、Shape/Stride、Cache Stride 和原始数据 | 用非方矩阵验证转置 View，并说明 Working Set 曲线边界 | 可用时查看额外 PMU 事件 |
| 3 | 朴素、换序和分块矩阵乘；比较优化级别；完成 mutex/atomic 测试 | 用汇编或向量化报告解释一次收益或无收益 | 与成熟矩阵库做同条件对照 |
| 4 | Stable Softmax、极端输入正确性、实验报告及 Gate A/Gate 1 复盘 | 复验一个失败假设并限定结论 | [[#14.6 ggml 张量字段对照|ggml 字段阅读]] |

---

# 6. 模块 0｜实验方法、仓库与基线

## 6.1 学习目标

在开始数学和 C++ 前，先建立统一实验纪律，避免后面得到不可复现或错误的性能结论。

## 6.2 必须学习

**C++ 测量约定**。先用 `std::chrono::steady_clock`，建立朴素 baseline，保留与预期相反的结果。运行时提供输入，确保计算结果可观察（例如计时后核对校验和），把日志、I/O 和结果报告移出计时区间。固定分配与初始化是否计时，预热后重复并保存原始样本。检查优化后汇编，确认工作未被消除、常量折叠或移出计时区间；不靠在核心循环加 `volatile` 或 `asm volatile` 保证正确性。Debug、Sanitizer 与 Release 性能构建分开，记录编译器版本、flags、硬件、dtype、输入规模及计时边界。按需引入 Google Benchmark。有效带宽用声明口径的字节数除以时间，实际 DRAM 流量需要独立证据。

- 什么是 Baseline；
- 为什么性能实验需要 Warm-up；
- 为什么不能只报告单次最快值；
- 均值、中位数、P95 的基本区别；
- 单变量实验原则；
- 随机种子和依赖版本；
- CPU Wall Time 与进程 CPU Time 的区别；
- Debug 与 Release 编译差异；
- 原始数据、处理脚本和图表分离；
- 正确性测试必须先于性能测试。

## 6.3 必做任务

- [ ] 创建 Monorepo 或 Stage 1 工作目录；
- [ ] 配置 Python 环境与 `pyproject.toml`；
- [ ] 配置 CMake；
- [ ] 按路线图 §3 建仓，Benchmark 源码放模块内，数据与报告放 `reports/stage-1/`；
- [ ] 编写环境收集脚本；
- [ ] 编写 Python 与 C++ 的最小测试；
- [ ] 编写统一 Benchmark 配置格式；
- [ ] 保存第一次空载计时和最小数组操作计时，作为工具链验证。

## 6.4 AI 刻意练习

先自己回答：

- 为什么单次运行时间不能作为可靠结论？
- Warm-up 在 Python、CPU Cache 和 JIT 场景中分别可能消除什么干扰？
- Debug 编译和 Release 编译结果为什么不能直接比较？

再使用：

```text
我正在建立性能实验规范。请不要直接给标准答案。
请一次只问我一个问题，检查我是否理解 Baseline、Warm-up、重复测量、单变量实验和正确性优先。
当我的回答缺少变量控制或统计意识时，请继续追问。
```

## 6.5 完成证据

- [ ] `make test` 或等价命令可运行；
- [ ] `make benchmark` 或等价命令可运行；
- [ ] 环境报告能自动生成；
- [ ] 第一份实验卡完整填写；
- [ ] AI 追问记录中至少暴露一个原本忽略的实验变量。

---

# 7. 模块 1｜线性代数与张量直觉

## 7.1 学习目标

不是完成线性代数课程，而是建立后续张量计算和 Transformer Shape 推导需要的操作直觉。

## 7.2 必须学习

### 向量与空间

- 向量既可以表示方向，也可以表示一组有顺序的特征；
- 向量加法、数乘、长度和方向；
- 点积的代数形式与几何直觉；
- 正交和相似度；
- Batch 中多个向量的表示。

### 矩阵

- 矩阵作为二维数组；
- 矩阵作为线性变换；
- 矩阵乘法的 Shape 约束；
- 为什么矩阵乘法不是逐元素乘法；
- 转置；
- 逆矩阵和秩的工程直觉；
- 参数矩阵如何把输入特征映射到输出特征。

### 张量与 Shape

- 0D、1D、2D、ND Tensor；
- Batch、Feature、Sequence、Channel 等维度的语义；
- Shape Algebra；
- Reduction 维度；
- 维度变换是否改变元素数量；
- 为什么同一块数据可以有不同 View。

### 只要求直觉

- 特征值/特征向量；
- 协方差矩阵；
- PCA；
- SVD。

这些只要求回答“解决什么问题”和“在 ML 中为什么会出现”，不要求严格证明。

## 7.3 学习方式

每个概念执行：

1. 手画二维例子；
2. 手算一个小矩阵；
3. 用 NumPy 验证；
4. 改变 Shape，故意制造错误；
5. 用语言解释输入输出；
6. 迁移到一个新场景。

## 7.4 最小代码任务

- [ ] 手算矩阵乘的输出 Shape、FLOPs 和输入输出字节数。M×K 乘 K×N 的乘加计 MN(2K−1) FLOPs；使用约 2MNK 口径时注明 FMA 计为两个 FLOPs。

- [ ] 纯 Python 实现向量点积；
- [ ] 纯 Python 双循环实现矩阵乘法；
- [ ] NumPy 实现同样计算；
- [ ] 比较逐元素乘法和矩阵乘法；
- [ ] 实现 Shape 检查；
- [ ] 使用 `einsum` 表达至少三种计算；
- [ ] 写 20 道 Shape 推导题；
- [ ] 制造 5 个非法 Shape，并解释错误原因。

## 7.5 AI 刻意练习

### 先写后挑错

```text
这是我对“矩阵乘法为什么可以看成线性变换”的理解：

【粘贴自己的解释】

请不要夸我。请指出：
1. 哪些地方只是在复述公式？
2. 哪些地方没有解释输入空间和输出空间？
3. 哪些 Shape 边界没有说清？
4. 请给我两个反例或追问。
```

### 只提问不给答案

```text
请围绕矩阵乘法、转置、Reduction 和 Shape Algebra 对我进行苏格拉底式提问。
一次只问一个问题，不要直接给答案。
从二维矩阵开始，逐步升级到 Batch Matrix Multiplication。
```

### 迁移练习

```text
我刚学习矩阵作为线性变换。
请给我一个与机器学习无关的新场景，让我解释矩阵如何表示该场景中的变换。
不要提供答案。
```

## 7.6 自测题

1. 为什么 `(m, k) @ (k, n)` 的结果是 `(m, n)`？
2. 矩阵乘法与逐元素乘法分别保留了什么结构？
3. 为什么转置可能不复制底层数据？
4. Reduction 后为什么可能需要 `keepdims`？
5. 一个 `(batch, feature)` 的输入乘 `(feature, output)` 权重时，每一维分别表示什么？
6. 如果交换矩阵乘法顺序，为什么结果通常不同甚至无法计算？
7. SVD 在压缩或低秩近似中解决什么问题？

## 7.7 完成证据

- [ ] 代码和手算结果一致；
- [ ] Shape 测试覆盖正常、边界和非法输入；
- [ ] 能脱稿解释点积、矩阵乘法和张量维度；
- [ ] 至少完成一次迁移练习；
- [ ] AI 追问后重新写过一次解释。

---

# 8. 模块 2｜微积分、梯度与优化直觉

## 8.1 学习目标

理解“模型参数为什么能通过损失函数更新”，为 Stage 3 的反向传播与 Autograd 做准备。

## 8.2 必须学习

- 函数、输入、输出和参数；
- 导数作为局部变化率；
- 偏导数；
- 梯度的方向含义；
- 方向导数；
- 链式法则；
- 多层函数中的局部梯度相乘；
- 梯度下降；
- 学习率过大、过小和合适时的表现；
- 局部最优、鞍点只要求直觉；
- 有限差分 Gradient Check。

## 8.3 必做实现

- [ ] 一元二次函数的数值导数；
- [ ] 二元函数的偏导数与梯度；
- [ ] 梯度下降求最小值；
- [ ] 画出不同学习率的收敛曲线；
- [ ] 实现有限差分 Gradient Check；
- [ ] 手工推导两层复合函数；
- [ ] 对比解析梯度和数值梯度误差。

## 8.4 必做故障注入

- [ ] 学习率过大导致震荡或发散；
- [ ] 学习率过小导致几乎不移动；
- [ ] 梯度符号写反；
- [ ] 有限差分步长太大；
- [ ] 有限差分步长太小导致浮点误差；
- [ ] 忘记某一层链式法则因子。

## 8.5 AI 刻意练习

```text
我会解释链式法则。请像严格面试官一样连续追问我。
规则：
- 一次只问一个问题；
- 不要直接给答案；
- 当我只会背公式时，要求我用计算图、数值例子或反例解释；
- 最后给我一个新的复合函数，让我独立推导。
```

```text
下面是我对“梯度为什么指向局部增长最快方向”的解释：

【自己的解释】

请指出错误、遗漏和含糊处。请区分哪些是直觉描述，哪些是严格结论，不要为了鼓励我而降低标准。
```

## 8.6 自测题

1. 导数、偏导数和梯度分别是什么？
2. 为什么沿负梯度方向更新？
3. 链式法则在神经网络中起什么作用？
4. 数值梯度为什么只能用于验证，不适合正常训练？
5. 有限差分的 `epsilon` 为什么不能无限小？
6. Loss 下降很慢时，除了学习率还可能有什么原因？

## 8.7 完成证据

- [ ] 能手算简单复合函数梯度；
- [ ] 数值梯度与解析梯度在合理误差范围内一致；
- [ ] 有不同学习率对照图；
- [ ] 有至少两个失败配置及原因分析；
- [ ] 能不用公式先解释链式法则，再补公式。

---

# 9. 模块 3｜概率、统计与信息论最小基础

## 9.1 学习目标

理解 ML 中损失、数据分布和不确定性的基本语言，不进行概率论全面学习。

## 9.2 必须学习

- 随机变量；
- 联合概率、边缘概率、条件概率；
- 独立与条件独立；
- 贝叶斯公式；
- 期望与方差；
- 样本均值与总体期望的区别；
- 极大似然估计；
- Entropy；
- Cross-Entropy；
- KL Divergence；
- Monte Carlo Estimation 直觉。

## 9.3 学习重点

不要只背定义，必须能够回答：

- 这个量比较了什么？
- 输入是什么分布或样本？
- 输出是标量还是向量？
- 值变大或变小意味着什么？
- 在分类和语言模型中为什么会出现？
- 有什么常见误读？

## 9.4 必做实现

- [ ] 用 NumPy 计算均值、方差；
- [ ] 验证线性期望的简单例子；
- [ ] 实现 Bernoulli Log-Likelihood；
- [ ] 实现 Entropy、Cross-Entropy、KL Divergence；
- [ ] 用采样估计一个简单期望；
- [ ] 比较样本数量对 Monte Carlo 误差的影响。

## 9.5 AI 交叉练习

```text
我正在学习 Entropy、Cross-Entropy、KL Divergence 和 Negative Log-Likelihood。
请不要按顺序讲解，也不要直接给答案。
请交叉提问，重点考察：
- 它们的输入是什么；
- 是否对称；
- 最小值何时出现；
- 在分类任务中分别扮演什么角色；
- 哪些概念容易混淆。
```

## 9.6 故意留错练习

```text
请写一段关于最大似然、交叉熵和 KL Divergence 的解释，并故意埋两个概念性错误。
不要告诉我错误在哪里。我会先审查，再由你核对。
```

> [!warning] 使用限制
> “故意留错”只用于已经学习过的内容。第一次接触概念时不使用，避免形成错误记忆。

## 9.7 完成证据

- [ ] 能解释 Cross-Entropy 为什么使用 `log`；
- [ ] 能解释 KL Divergence 为什么不对称；
- [ ] 能从最大似然角度理解常见损失；
- [ ] 能区分样本统计量和总体量；
- [ ] 交叉练习中能够稳定区分四个相似概念。

---

# 10. 模块 4｜浮点数与数值稳定性

## 10.1 学习目标

理解“数学上正确”为什么不等于“计算机上稳定”，为混合精度、量化和 GPU 推理打基础。

## 10.2 必须学习

- 浮点数的符号、指数和尾数直觉；
- 可表示范围与有效精度；
- Overflow 与 Underflow；
- 舍入误差；
- 大数加小数的问题；
- `log(0)`；
- 普通 Softmax 的溢出；
- 减最大值的 Stable Softmax；
- Log-Sum-Exp；
- Stable Sigmoid；
- BCE With Logits 的稳定性动机；
- FP32、FP16、BF16 的范围与精度权衡；
- Gradient Check 中步长与精度。

## 10.3 主实验 A｜数值稳定性

### 实验矩阵

| 实验 | 主要变量 | 必测内容 |
|---|---|---|
| Softmax | Logit 幅度 | 普通实现、Stable 实现、NaN/Inf |
| Sigmoid | 输入绝对值 | 普通实现、分支稳定实现 |
| Log-Sum-Exp | 数值范围 | 直接计算、稳定计算 |
| Dtype | FP64/FP32/FP16 | 误差、Overflow、运行时间 |
| Gradient Check | `epsilon` | 解析梯度与数值梯度误差 |
| 累加误差 | 元素数量与顺序 | 正序、逆序、不同 Dtype |

### 必须保存

- 原始输入；
- 输出；
- 是否出现 NaN/Inf；
- 绝对误差和相对误差；
- Dtype；
- 实验环境；
- 图表和结论；
- 适用边界。

## 10.4 AI 刻意练习

```text
这是我对 Stable Softmax 的解释：

【自己的解释】

请不要直接重写答案。请逐项检查：
1. 我是否说明了普通实现在哪里溢出？
2. 我是否解释了减最大值为什么不改变最终概率？
3. 我是否区分了数学等价和浮点稳定？
4. 我是否说明了仍可能出现的边界问题？
然后提出三个测试问题。
```

```text
请给我五个数值稳定性故障案例，只描述现象和输入，不给原因。
我要判断是 Overflow、Underflow、舍入误差、灾难性消减还是错误公式。
```

## 10.5 通关信号

- [ ] 不看资料写出 Stable Softmax；
- [ ] 能证明减最大值不改变 Softmax；
- [ ] 能解释 BF16 和 FP16 的主要取舍；
- [ ] 能设计输入稳定复现 Overflow；
- [ ] 能区分绝对误差和相对误差；
- [ ] 报告中没有“FP16 一定更快”一类无条件结论。

---

# 11. 模块 5｜NumPy、内存布局与向量化

## 11.1 学习目标

从“会调用 NumPy”提升到“能解释数组如何映射到底层内存，以及操作为什么复制或不复制”。

## 11.2 必须学习

### Shape 与 Broadcasting

- Broadcasting 的尾维对齐规则；
- 标量、向量、矩阵之间的广播；
- Reduction 与 `axis`；
- `keepdims`；
- Shape Assertion；
- 静默广播风险。

### 内存表示

- C-order 与 Fortran-order；
- `shape`、`strides`、`itemsize`；
- Contiguous；
- View 与 Copy；
- `reshape` 何时可以返回 View；
- `transpose` 为什么通常只改 Stride；
- 切片、Fancy Indexing 与 Boolean Indexing 的复制行为；
- 非连续数组的代价。

### 向量化

- Python 循环解释器开销；
- ufunc；
- 批量运算；
- 临时数组；
- 向量化不一定更省内存；
- 小数据规模下调用开销；
- 算法复杂度和内存带宽仍然重要。

## 11.3 主实验 B｜内存布局与向量化

- [ ] 手算原数组、跨步或转置视图和连续副本的 byte stride 与逻辑字节数（元素数 × itemsize），核对 strides、nbytes 及底层内存共享。

### 实验组 1：Loop vs Vectorization

- Python 单循环；
- Python 双循环；
- NumPy 向量化；
- 不同数据规模；
- 记录时间、内存和误差。

### 实验组 2：View vs Copy

- 基本切片；
- Fancy Indexing；
- `reshape`；
- `transpose`；
- 修改子数组，观察原数组；
- 使用 `np.shares_memory` 或等价方式验证。

### 实验组 3：Stride 与访问顺序

- 连续数组；
- 转置后的非连续 View；
- 不同轴 Reduction；
- 行优先与列优先遍历；
- 不同数组规模。

### 实验组 4：临时数组

- 链式表达式；
- 分步表达式；
- In-place 操作；
- 内存峰值；
- 正确性和可读性权衡。

## 11.4 必做故障注入

- [ ] 静默广播得到 Shape 正确但语义错误的结果；
- [ ] `reshape` 在非连续数组上失败或产生 Copy；
- [ ] Fancy Indexing 被误认为 View；
- [ ] In-place 修改破坏后续计算；
- [ ] 向量化产生巨大临时数组导致内存压力；
- [ ] 只测小数组后误判性能。

## 11.5 AI 刻意练习

```text
请给我 10 道 NumPy Shape 与 Broadcasting 判断题。
不要一次给完答案。每次只给一道题，要求我写出：
- 输入 Shape；
- 对齐过程；
- 输出 Shape；
- 是否可能产生语义错误。
我回答后再反馈并升级难度。
```

```text
我会给出一段 NumPy 代码和我对 View/Copy 的判断。
请不要直接改代码。请通过提问引导我检查：
- 底层数据指针；
- strides；
- contiguous 标志；
- 修改是否共享；
- 是否创建临时数组。
```

## 11.6 完成证据

- [ ] 20 道 Broadcasting 题达到稳定正确；
- [ ] 能根据 `shape + strides + itemsize` 解释元素地址变化；
- [ ] 有 Loop/Vectorization 随数据规模变化的曲线；
- [ ] 有至少一个“向量化反而不理想”的失败案例；
- [ ] 有内存共享验证测试；
- [ ] 所有结论标明数据规模和环境。

---

# 12. 模块 6｜C++ 基础与资源生命周期

## 12.1 学习目标

达到“能读懂、能小规模修改、能正确管理资源”的系统语言能力，不追求语言特性大全。

## 12.2 学习顺序

**依赖顺序**。类型、初始化与作用域 → 引用、存储期与对象生命周期 → 类、容器和 RAII → 借用视图与 Copy/Move → 编译诊断、测量与简单并发。首次多文件构建前置到 Week 1；模板及 Lambda 遇到项目用例再补。

| 层级 | 深度 |
|---|---|
| P0 当前独立掌握 | 基础类型、初始化、作用域、左值/右值、引用、指针、const；类、构造/析构、自动与动态存储期、对象生命周期；值语义、Copy/Move、RAII、Rule of Zero；vector、array、span、unique_ptr；所有权、悬空引用、迭代器失效和常见 UB。 |
| P1 通过项目掌握 | 函数/类模板、Lambda 与捕获、STL 算法和迭代器、optional、string_view、chrono；异常与错误处理；多文件、编译/链接、静态/动态库和 C ABI 基础；CMake target/CTest、GDB、ASan、UBSan；mutex/atomic、对象布局、alignment/padding。 |
| P2 随后续问题深化 | 内存模型与 Memory Ordering、多线程资源管理、SIMD、Allocator、Concepts、constexpr、泛型 Kernel、CUDA C++ Host/Device、PyTorch C++ Extension。 |
| P3 暂缓 | 高级模板元编程、复杂 SFINAE、CRTP 深入、Coroutines、Modules、无锁数据结构、自研智能指针或 STL、独立大型内存池。 |

CPU 目标默认 C++20，以成熟的 C++11–17 能力和 C++20 的 `std::span` 为主。Ranges、Coroutines、Modules 由后续真实问题触发。

CMake 目标使用 cxx_std_20。学习 std::mutex 与 lock_guard 对复合状态的保护，以及 std::atomic 对独立计数器的更新。

### 1. 编译与链接

- 源文件、头文件、目标文件、可执行文件；
- 编译错误、链接错误和运行时错误；
- Include Guard；
- 静态库、动态库只要求定位；
- Debug/Release；
- 编译器优化级别。

### 2. 值、引用与生命周期

- 值语义；
- 左值、右值只要求工程直觉；
- 引用与指针；
- `const`；
- 栈和堆；
- 对象构造、析构；
- 悬空引用与悬空指针。

### 3. RAII 与资源管理

- RAII；
- `std::vector`；
- `std::array`；
- `std::span`；
- `std::unique_ptr`；
- `std::shared_ptr` 的适用边界；
- 自定义资源包装类；
- Exception Safety 基础；
- 错误码和异常的取舍。

### 4. Copy 与 Move

- Copy Constructor；
- Move Constructor；
- Copy/Move Assignment；
- `std::move` 只是转换为可移动语义；
- 被移动对象的有效但未指定状态；
- 什么时候 Move 可能没有收益；
- Rule of Zero 优先。

### 5. 工程基础

- CMake Target；
- 编译选项；
- 单元测试；
- AddressSanitizer；
- Benchmark；
- 日志和错误信息。

## 12.3 必做小练习

- [ ] 用多线程分别更新由 mutex 保护的复合状态与 atomic 计数器。join 后断言总数和不变量，解释单个 atomic 为何无法保护跨字段不变量。

- [ ] 按 [[#14.3 必须完成的实验|实验 C 的 Buffer/View 任务]] 用 `std::vector<float>` 和 `std::span` 完成 Owner、借用视图与失效测试。优先使用 Rule of Zero，并用断言核对 Copy 独立性和 Move 后目的对象的数据。若移动后源对象仍持有旧 Shape，按接口契约限制其使用或维护一致的空状态。
- [ ] 用 CMake 建立多文件 Library + Test target，启用 CTest；用 GDB 或 Sanitizer 留下一次诊断证据，其中至少一次隔离的越界或 Use-after-free 用 ASan 检查。
- [ ] 在现有 Reference 或 Benchmark 中用一个简单模板和 Lambda 比较两组输入；验证捕获与调用期间的生命周期。
- [ ] 在现有参数与报告入口用 `string_view` 读取短期借用文本、`optional` 表达缺省项，用 `chrono` 测量。记录异常与错误码选用、一个对象的 `sizeof/alignof` 与 padding，并解释静态库、动态库和 C ABI 在构建中的角色。
- 可选：比较 Copy/Move 的时间或对象计数。需要为 Stage 2 预习独占句柄时，可写一个最小资源包装；CPU Buffer 直接复用 vector。

## 12.4 AI 刻意练习

```text
请扮演严格的 C++ Code Reviewer。
我会提交一段资源管理代码。
不要直接给重写版本，先通过问题要求我检查：
- 资源所有权是谁；
- 生命周期何时结束；
- 是否可能重复释放；
- 是否存在悬空引用；
- Copy/Move 语义是否合理；
- 异常路径是否泄漏。
一次只指出一个最高风险问题。
```

```text
请围绕 RAII、unique_ptr、shared_ptr、span、引用和裸指针对我进行交叉提问。
重点考察“所有权”和“生命周期”，不要考语法冷知识。
```

## 12.5 自测题

1. RAII 解决的核心问题是什么？
2. `std::span` 为什么不拥有数据？
3. `unique_ptr` 与 `shared_ptr` 的成本和语义差异是什么？
4. `std::move` 为什么不保证发生移动？
5. 为什么 Rule of Zero 通常优于手写析构和 Copy/Move？
6. 引用和指针各自适合表达什么？
7. 编译错误、链接错误和运行时错误如何区分？

## 12.6 完成证据

- [ ] C++ 实验通过单元测试；
- [ ] Sanitizer 无未解释错误；
- [ ] 能画出至少两个对象的所有权图；
- [ ] 能解释 Copy/Move 的真实触发条件；
- [ ] 至少有一个资源错误故障注入案例；
- [ ] CMake 可一键构建测试和 Benchmark。

---

# 13. 模块 7｜CPU Cache、虚拟内存与 NUMA

## 13.1 学习目标

建立“数据从内存到 CPU 执行单元”的基本路径，为后续 GPU 显存、PCIe 和 DMA 学习建立类比。

## 13.2 必须学习

### Cache 与局部性

- L1/L2/L3 的层级概念；
- Cache Line；
- 时间局部性；
- 空间局部性；
- Cache Hit/Miss；
- 顺序访问和跨步访问；
- Working Set；
- Cache Capacity；
- False Sharing 只了解定位。

### 虚拟内存

- 虚拟地址与物理地址；
- Page；
- Page Table；
- TLB；
- Minor/Major Page Fault 基本区别；
- `mmap` 的定位；
- `mlock` 与锁页；
- Swap 的影响；
- 为什么 DMA 需要稳定的物理页映射或等价机制。

### NUMA

- CPU Socket；
- Local/Remote Memory；
- NUMA Node；
- 线程和内存亲和性；
- 为什么远端内存访问更慢；
- `numactl` 和系统拓扑查看。

## 13.3 主实验 C｜C++ Cache Benchmark

- [ ] 对比朴素与循环交换或分块矩阵乘。固定 dtype、Shape 和编译参数，对照可信 reference 后再计时。随后固定实现，单独比较 -O2/-O3 并收集可用的向量化证据。

### 核心变量

- 数组规模：小于 L1、接近 L2、接近 L3、远大于 LLC；
- 访问步长：1、2、4、8、16、Cache Line 相关步长；
- 访问顺序：Sequential、Strided、Random；
- 布局：Row-major、Column-major；
- 编译模式：Debug、Release；
- 重复次数和 CPU 亲和性。

### 必测指标

- Wall Time；
- CPU Cycles；
- Instructions；
- Cache References；
- Cache Misses；
- Branch 指标只作为辅助；
- Page Fault；
- 吞吐或每元素时间。

### 推荐命令

```bash
perf stat -e cycles,instructions,cache-references,cache-misses,page-faults ./benchmark
```

> [!warning] 工具限制
> 不同平台可用的硬件事件不同。若 `perf` 权限受限，应记录限制，并使用可用事件或系统工具替代，不伪造数据。

## 13.4 可选实验 D｜`mmap`、`mlock` 与 Page Fault

仅在系统权限允许时进行：

- 文件映射或匿名映射；
- 首次访问与重复访问；
- Prefault；
- `mlock` 前后；
- Page Fault 数量；
- 延迟分布。

该实验不作为通关阻塞项。

## 13.5 AI 刻意练习

```text
请给我一个 C++ 数组访问程序的实验现象，不告诉我原因。
让我从 Cache Line、Working Set、Stride、编译优化、Page Fault 和 NUMA 中提出假设。
你只能通过追问帮助我排除假设，不要直接给结论。
```

```text
这是我对“为什么列优先遍历 Row-major 矩阵更慢”的解释：

【自己的解释】

请检查我是否混淆了语言规范、内存布局、Cache Line 和硬件预取。
请给出一个可能让该结论不成立的边界场景。
```

## 13.6 完成证据

- [ ] 曲线中能看到 Working Set 或 Stride 变化造成的性能变化；
- [ ] 使用 `perf` 或等价证据支持结论；
- [ ] 能解释 Cache Miss 与总时间不总是严格线性；
- [ ] 能解释虚拟地址、物理页和 DMA 的基本关系；
- [ ] 能画出 CPU Core → Cache → Memory 的路径；
- [ ] 结论明确限定在本机 CPU、编译器和数据规模下。

---

# 14. 主项目｜Tensor & Memory Performance Lab（CPU 部分）

## 14.1 项目问题

> [!question] 项目总问题
> 同一个张量计算，在不同数值实现、内存布局、访问顺序和语言实现下，正确性、误差、内存行为和运行时间如何变化？

## 14.2 推荐目录

沿用路线图 §3 的仓库根目录。下图仅展示本阶段使用的路径，Benchmark 源码放在模块内。

```text
ai-compute-systems-lab/
├── README.md
├── pyproject.toml
├── CMakeLists.txt
├── foundations/
│   ├── numerical_stability/
│   │   ├── softmax.py
│   │   ├── sigmoid.py
│   │   ├── logsumexp.py
│   │   └── gradient_check.py
│   ├── numpy_memory/
│   │   ├── broadcasting.py
│   │   ├── view_copy.py
│   │   ├── stride.py
│   │   └── vectorization.py
│   └── cpp_cache/
│       ├── include/
│       ├── src/
│       ├── tests/
│       └── benchmarks/
├── scripts/
├── tests/
├── reports/stage-1/   # 原始 CSV/JSON、图表、失败实验与 Gate Review
└── docs/
    ├── environment.md
    └── design.md
```

## 14.3 必须完成的实验

以下六项映射到现有 A/B/C，保留原实验编号及可选 D（虚拟内存）。所有交付沿用实验卡和 `reports/stage-1/`。

| C++ 实践 | 现有实验 | 核心证据 |
|---|---|---|
| 资源生命周期与 Tensor Buffer | C，模块 6 | vector 管理连续 FP32，span/span<const float> 借用；测试 Copy/Move、size/capacity、越界和重分配失效。 |
| Tensor Shape、Stride 与布局 | B 的 NumPy reference + C 的 C++ 视图 | 一维存储表示二维 Row-major；借用 span 底层连续范围，用 Shape/Stride 实现非连续转置；与显式 Copy 对照。 |
| CPU Cache 与内存访问 | C，模块 7 | 连续/跨步、行/列遍历、Working Set 扫描、向量化；PMU 不可用时保留工具输出、时间曲线与汇编，缺失指标标为未测。 |
| 矩阵乘法与复用 | C，模块 7 | 朴素、循环换序与 Blocking 共用 reference；分别改变实现与编译级别。推导 FLOPs 和字节数，解释计算复杂度、访存与执行效率；若对比成熟库，记录线程数、dtype 与 flags。 |
| 并发与基础内存语义 | C，模块 6 | 解释两个线程无同步访问同一对象且至少一个写入时为何构成 Data Race；用 mutex 保持复合不变量、atomic 保证简单计数。固定操作数与线程数测同步成本，并记录争用条件；计数偏差无法可靠检测数据竞争。 |
| 数学与数值 | A/B、Gate A | 保留 NumPy、Stable Softmax、梯度与误差证据，沿用数学门禁。 |

`offset = row * stride_row + col * stride_col`（以元素计）。转为字节偏移时乘 `sizeof(float)`；用非方阵验证转置后维度和 stride 交换。在正常测试中用 `reserve(capacity + 1)` 强制重分配，依据规则判定旧 View 失效，不访问旧 View。独立 ASan 负例可以触发一次越界或 Use-after-free，正常测试与 Benchmark 只走有定义的路径。

### 实验 A｜数值稳定性

- [ ] 普通与 Stable Softmax；
- [ ] 普通与 Stable Sigmoid；
- [ ] Log-Sum-Exp；
- [ ] FP32/FP16 或可用 Dtype 的误差；
- [ ] Gradient Check；
- [ ] 至少三个数值故障输入。

### 实验 B｜NumPy 内存与向量化

- [ ] Python Loop vs NumPy；
- [ ] View vs Copy；
- [ ] Contiguous vs Non-contiguous；
- [ ] 行列访问；
- [ ] 不同数据规模；
- [ ] 一个向量化失败案例。

### 实验 C｜C++ Cache

- [ ] 用 RAII 实现或封装二维 Tensor/Buffer，验证越界、所有权、move 后状态及 shape/stride。
- [ ] 对比朴素与循环交换或分块矩阵乘。固定 dtype/shape，与可信 reference 验证，并单独比较 -O2/-O3 和向量化证据。
- [ ] Sequential vs Strided vs Random；
- [ ] Row-major vs Column-major；
- [ ] 不同 Working Set；
- [ ] Debug vs Release；
- [ ] `perf` 数据或替代证据与未验证项；
- [ ] Sanitizer 检查。

### 实验 D｜虚拟内存（可选）

- [ ] Page Fault；
- [ ] `mmap`；
- [ ] `mlock`；
- [ ] 限制说明。

## 14.4 实验卡模板

```markdown
---
title: 实验名称
tags:
  - experiment
stage: Stage 1
project: Tensor & Memory Performance Lab（CPU 部分）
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

- [ ] 项目解决的问题；
- [ ] 环境和依赖；
- [ ] 一键运行命令；
- [ ] 正确性测试；
- [ ] 实验矩阵；
- [ ] 关键图表；
- [ ] 三个主要结论；
- [ ] 一个失败实验；
- [ ] 已知限制；
- [ ] 后续如何连接 Stage 2。

---

## 14.6 ggml 张量字段对照

**可选，Stage 1 后期约 1–2 h**。打开 [ggml 的 include/ggml.h](https://github.com/ggml-org/ggml/blob/master/include/ggml.h)，阅读 `struct ggml_tensor` 与少量直接相关接口，记录所读 Commit SHA 和 `include/ggml.h` 路径。以张量字段和计算机制为对照，Modern C++ 编码约定以本阶段资源管理和接口规则为准。

- 用一张表解释 `type`、`ne[]`、`nb[]`、`data` 和 `buffer`。说明 Shape、字节步长、backend buffer 与数据地址的关系，避免把设备地址当普通 CPU 指针解引用。
- 对照实验 B/C 画出 `view_src` 与 `view_offs`，解释转置如何只改元数据，以及视图如何借用源 Tensor。
- 说明 `op` 与 `src[]` 怎样记录计算关系。比较 ggml 维度顺序与 NumPy 的行列表示，解释量化 Block 的类型大小和行跨度为何不能套用 FP32 逐元素公式。

阅读到能回答以上三项即收敛。完整构建、全库源码和 llama.cpp 推理流程留给后续项目需要。

---

# 15. AI 刻意练习系统

## 15.1 AI 的角色边界

> [!important] 默认协作契约
> 学习模式下，AI 的默认角色不是答案生成器，而是：
>
> - 提问者；
> - 陪练者；
> - 挑错者；
> - Code Reviewer；
> - 实验设计审查者；
> - 反方辩手；
> - 复习调度助手。
>
> 只有在完成一次独立尝试、明确卡点或需要核对事实时，才让 AI 给出完整解释或参考实现。

## 15.2 每个知识点的 AI 使用循环

### 第一步：闭卷提取

先写：

- 概念解决什么问题；
- 输入输出；
- 核心变量；
- 一个例子；
- 一个失败场景；
- 自己不确定的地方。

### 第二步：AI 挑错

```text
这是我对【主题】的闭卷理解：

【自己的回答】

请不要夸我，也不要直接重写。
请指出：
1. 事实错误；
2. 模糊或偷换概念；
3. 只背结论、没有机制的地方；
4. 缺失的边界条件；
5. 两个能暴露漏洞的追问。
```

### 第三步：只提问

```text
围绕【主题】对我进行苏格拉底式提问。
一次只问一个问题，不给答案。
优先要求我画 Shape、写伪代码、预测实验结果或解释失败案例。
```

### 第四步：最小实现

自己先写代码。卡住时使用：

```text
这是我的代码和当前现象：

【代码/错误/数据】

不要直接给最终代码。请一次只问一个诊断问题，引导我定位问题。
只有在我明确说“给提示”时，才提供最小提示。
```

### 第五步：迁移

```text
我刚完成【概念】。
请给我一个与原例子不同的新场景或新 Shape，不给答案。
我要用同一机制解释或实现。
```

### 第六步：交叉练习

每完成 2～3 个相似概念后，让 AI 混合提问，例如：

- View / Copy / Contiguous / Stride；
- Entropy / Cross-Entropy / KL / NLL；
- Pointer / Reference / Span / Smart Pointer；
- Cache Miss / Page Fault / TLB Miss；
- Overflow / Underflow / Cancellation / Rounding。

## 15.3 难度调节

| 表现 | 难度调整 |
|---|---|
| 连续正确且无需停顿 | 增加反例、边界输入和迁移题 |
| 能答定义但不会解释机制 | 要求画图、手算或预测实验 |
| 频繁答错但能理解反馈 | 回到更小例子，减少变量 |
| 完全无法开始 | 允许 AI 给一个最小提示，不给完整答案 |
| 能实现但不会诊断 | 故障注入和只提问 Debug |
| 能解释但记忆不稳 | 间隔提取和交叉练习 |

## 15.4 AI 输出可信度规则

- 数学、C++ 语义和工具行为需用教材、语言标准参考或官方文档核对；
- AI 给出的 Benchmark 结论不能替代本机实验；
- AI 给出的代码必须通过测试、Sanitizer 和实际运行；
- AI 无法证明“性能一定更快”；
- 重要结论要保存来源和验证方式；
- 当 AI 与实验冲突时，先检查实验设计，再检查 AI 解释，不盲信任任何一方。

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

---

# 16. 复习、交叉练习与进度管理

## 16.1 间隔复习建议

对核心知识点建议安排：

- 第 1 次：学习后 1～2 天；
- 第 2 次：约 1 周后；
- 第 3 次：约 3～4 周后；
- Gate Review 前：综合闭卷测试。

间隔仅作建议，应根据遗忘情况调整。

## 16.2 每次复习必须做什么

- 不先看笔记；
- 写概念、公式或伪代码；
- 预测一个实验结果；
- 回答一个边界问题；
- 做一道迁移题；
- 再核对资料和 AI 反馈。

## 16.3 交叉练习题组

### 题组 A｜数学与数值

- Softmax / Log-Sum-Exp / Cross-Entropy；
- Gradient / Chain Rule / Gradient Check；
- FP16 Overflow / Underflow / Rounding。

### 题组 B｜数组与内存

- Shape / Broadcasting / Reduction；
- View / Copy / Stride / Contiguous；
- Vectorization / Temporary Array / Memory Bandwidth。

### 题组 C｜C++ 与系统

- Stack / Heap / RAII；
- Pointer / Reference / Span / Smart Pointer；
- Cache Miss / Page Fault / NUMA Remote Access。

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
stage: Stage 1
project: Tensor & Memory Performance Lab（CPU 部分）
status: planned
date:
```

```dataview
TABLE status AS 状态, date AS 日期, file.link AS 实验
FROM #experiment
WHERE stage = "Stage 1"
SORT date DESC
```

---

# 17. Stage 1 Gate Review

## 17.1 触发条件

满足任一条件触发 Review：

- 主项目 MVP 已经完成；
- 自认为全部基线通关标准已满足；
- 长期只有阅读，没有新代码或实验；
- 投入明显超出预期，但项目仍无法收敛；
- 想提前进入 Stage 2。

## 17.2 基线通关标准

### Gate A｜数学与数值基础（必修）

先闭卷自测，再补缺口。补齐预计需 5～20 小时，计入本阶段总预算。

- [ ] 推导矩阵乘和广播的 Shape、简单运算 FLOPs、张量字节数与 stride。
- [ ] 用链式法则推导线性/逻辑回归或两层网络中的一项梯度，并解释更新方向。
- [ ] 解释分布、期望、方差、最大似然、交叉熵，以及 logits 与概率的区别。
- [ ] 独立实现 Stable Softmax 与 Log-Sum-Exp，与可信 reference 对照。用极端 logits 解释溢出、舍入与误差。

证据包括简短推导、可执行 NumPy 测试和数值误差报告，复用实验 A/B。已有等价证据可以直接提交。

### 数值故障与精度

- [ ] 能解释 FP16 Overflow/Underflow 及实际影响；
- [ ] 至少三个数值错误案例有复现和修复。

### NumPy 与内存

- [ ] 能稳定推导 Shape 和 Broadcasting；
- [ ] 能解释 View、Copy、Stride、Contiguous；
- [ ] 能用实验说明向量化收益和边界；
- [ ] 有一个向量化或内存优化失败案例。

### C++

验收采用现有 Gate 1。提交目标、复现命令、测试及必要的闭卷解释；已经满足的能力可引用等价证据。

- [ ] 独立编写并运行多文件 C++20 程序，提供 CMake 构建和 CTest 命令。
- [ ] 用 vector/span 实现 Tensor Buffer/View，解释 Owner、View、RAII 和生命周期，用测试证明 Copy/Move 与引用、迭代器和视图失效边界。
- [ ] 提交隔离的 ASan 负例、一次 GDB 或 Sanitizer 诊断和修复后的正常测试结果。
- [ ] 提交矩阵计算、内存遍历及 mutex/atomic 测试。区分 Debug/诊断与 Release 测量，用数据解释至少一个内存性能问题。

### 体系结构与性能实验

- [ ] 区分理论 Cache 层级与本机计数。WSL2 或权限限制导致 PMU 不可用时，保留工具输出，以 Working Set/stride 曲线及可用的软件事件佐证，注明未实测项。

- [ ] 至少三组可复现对照（含数值正确性）及一条失败假设。
- [ ] 能解释 Cache Line、局部性、Working Set、Page、NUMA；
- [ ] 能使用 `perf` 或等价工具取得证据；
- [ ] 能用数据证明访问模式影响性能；
- [ ] 实验有 Warm-up、重复测量、原始数据和限制说明。

### 项目与表达

- [ ] Tensor & Memory Performance Lab CPU 实验可命令行运行；
- [ ] 有测试、Benchmark、报告和 README；
- [ ] 有至少一个完整失败实验；
- [ ] 能做 3 分钟项目讲解；
- [ ] 能回答本阶段唯一主问题。

## 17.3 高质量完成项

- [ ] ✦ 能读生成汇编或向量化报告，并结合对照解释优化收益和边界。

- [ ] ✦ 能根据 `shape + strides + itemsize` 手算简单元素地址；
- [ ] ✦ 能在本机实测并解释 Cache 层级/Working Set 的数量级变化；
- [ ] ✦ 能解释 `std::move` 的真实语义和不产生收益的场景；
- [ ] ✦ 能解释虚拟内存、物理页和 DMA 的基本联系；
- [ ] ✦ 实验数据能由脚本一键生成图表；
- [ ] ✦ AI 刻意练习记录显示至少三次“原理解被推翻或修正”；
- [ ] ✦ README 明确列出结论不适用的硬件和规模边界。

**v3.1 判定**：Pass 要求 Gate A 与全部必修基线均有可复现或等价证据。✦ 项为增强。没有模型质量或服务成本的实验可标 N/A，并注明原因。

## 17.4 Review 结果

- **Pass**：进入 Stage 2；
- **Extend**：知识基本到位但项目证据不完整，不增加新材料，优先补项目；
- **Downgrade**：长期只有阅读，删除可选内容，只保留 Stable Softmax、NumPy 内存、C++ RAII 和 Cache Benchmark 四个 MVP；
- **状态冻结（非 Gate 结果）**：现实时间或工作压力过高，保存状态，不提前学习后续主题。正式 Gate 结果只使用 Pass / Extend / Downgrade。

## 17.5 Gate Review 模板

```markdown
---
tags: [gate-review]
stage: Stage 1
status: pending
date: YYYY-MM-DD
---
# Stage 1 Gate Review
## 唯一主问题
## 最小可运行项目 / commit / 复现命令
## Reference 与正确性
## Baseline / 关键实验数据 / 图表
## 根因与失败假设
## 五维门禁（不适用项注明原因）
## 未验证事项与结论边界
## Gate 清单（含 Gate A / 基线 / 增强）
## 实际投入小时 / 剩余范围
## 结果：Pass / Extend / Downgrade
## 下一步唯一任务
```

---

# 18. 阶段学习清单

## 环境与实验规范

- [ ] 创建项目结构
- [ ] 建立 Python 与 C++ 构建流程
- [ ] 建立测试和 Benchmark 命令
- [ ] 记录环境基线
- [ ] 建立实验卡模板

## 数学基础

- [ ] 向量、矩阵、张量
- [ ] 点积和矩阵乘法
- [ ] Shape Algebra
- [ ] 矩阵乘 FLOPs、张量逻辑字节和 stride
- [ ] 导数、偏导数、梯度
- [ ] 链式法则
- [ ] 梯度下降
- [ ] 期望、方差、MLE
- [ ] Entropy、Cross-Entropy、KL

## 数值稳定性

- [ ] 浮点数直觉
- [ ] Overflow/Underflow
- [ ] Stable Softmax
- [ ] Log-Sum-Exp
- [ ] Stable Sigmoid
- [ ] FP32/FP16/BF16
- [ ] Gradient Check

## NumPy 与内存

- [ ] Broadcasting
- [ ] Reduction/keepdims
- [ ] reshape/transpose/einsum
- [ ] View/Copy
- [ ] Stride/Contiguous
- [ ] Vectorization
- [ ] 临时数组和内存峰值

## C++

- [ ] 编译与链接
- [ ] 值、引用、指针
- [ ] 栈与堆
- [ ] RAII
- [ ] vector/span
- [ ] unique_ptr/shared_ptr
- [ ] Copy/Move
- [ ] mutex、atomic 与最小并发测试
- [ ] CMake
- [ ] 测试和 Sanitizer

## 体系结构

- [ ] Cache 层级
- [ ] Cache Line
- [ ] 时间/空间局部性
- [ ] Working Set
- [ ] 虚拟内存和 Page
- [ ] TLB 基础
- [ ] NUMA 基础
- [ ] perf 基础

## 主项目

- [ ] 实验 A 数值稳定性
- [ ] 实验 B NumPy 内存
- [ ] 实验 C 二维 RAII 缓冲、Cache Benchmark 与矩阵乘对照
- [ ] 实验 D 虚拟内存（可选）
- [ ] 原始数据
- [ ] 自动图表
- [ ] README
- [ ] 失败实验
- [ ] 3 分钟讲解
- [ ] Gate Review

---

# 19. 推荐资料使用方式

### 19.1 主课程｜Stanford CS106L

[Fall 2026 官方目录](https://web.stanford.edu/class/cs106l/)。按当前实验查对应主题，课程作业和全套讲义可跳过。表中工时含对应练习，合计 15–25 h，计入 §5.1。

| 课程主题 | 掌握范围 | 本地实验 | 小时 | 通过证据 |
|---|---|---|---:|---|
| [Types & Structs](https://web.stanford.edu/class/cs106l/lectures/2026Fall-02-TypesAndStructs.pdf) | 类型、struct、对齐 | C 的 Shape/Stride | 1–2 | 解释 sizeof/alignof 并验证字段 |
| [Initialization & References](https://web.stanford.edu/class/cs106l/lectures/2026Fall-03-InitRef.pdf) | 初始化、作用域、const& | C 的 Buffer/View | 1–2 | 能标出引用有效期并验证只读接口 |
| [Containers](https://web.stanford.edu/class/cs106l/lectures/2026Fall-05-Containers.pdf) | vector、array、size/capacity | C 的 Buffer | 2–3 | 断言连续存储并解释重分配 |
| [Iterators & Pointers](https://web.stanford.edu/class/cs106l/lectures/2026Fall-06-Iterators.pdf) | 迭代器、指针、失效、算法 | B/C 内存遍历 | 1–2 | 说明失效条件并验证遍历结果 |
| [Classes](https://web.stanford.edu/class/cs106l/lectures/2026Fall-07-Classes.pdf) | 类、构造、析构、不变量 | C 的 Tensor Buffer | 1–2 | 拒绝非法 Shape 并验证生命周期 |
| [Class Templates & Const Correctness](https://web.stanford.edu/class/cs106l/lectures/2026Fall-08-TemplateClasses.pdf) | 简单类模板、const 接口 | C 的只读/可写 View | 2–3 | 用编译检查验证只读约束与模板实例化 |
| [Function Templates](https://web.stanford.edu/class/cs106l/lectures/2026Fall-09-FunctionTemplates.pdf) | 推导、实例化、定义可见性 | C 的矩阵 reference 检查 | 1–2 | 同一测试辅助函数能处理两种输入类型 |
| [Functions & Lambdas](https://web.stanford.edu/class/cs106l/lectures/2026Fall-10-LambdasAndFunctors.pdf) | 调用对象、值/引用捕获 | C 的计时包装与遍历 | 1–2 | 能解释捕获对象与调用的生命周期 |
| [Special Member Functions](https://web.stanford.edu/class/cs106l/lectures/2026Fall-12-SpecialMemberFunctions.pdf) | 默认操作、Copy、Rule of Zero | C 的 Buffer | 1–2 | 复制后修改副本不改变原对象 |
| [Move Semantics](https://web.stanford.edu/class/cs106l/lectures/2026Fall-13-MoveSemantics.pdf) | 右值、std::move、移动后状态 | C 的 Buffer | 2 | 验证目的对象，按被移动类型的契约检查源 |
| [RAII, Smart Pointers, & Building C++ Projects](https://web.stanford.edu/class/cs106l/lectures/2026Fall-16-RAIISmartPointers.pdf) | RAII、独占/共享、构建 | C 的 Owner/View 与故障测试 | 2–3 | 按作用域回收并提交一次隔离 ASan 证据 |

2026-11-30 核验：课程目录及讲义入口已核对。抓取时 Types 超时，Initialization/Containers/Classes 文件超限，Function Templates 返回 502，RAII/Smart Pointers 返回 404，Move PDF 可访问但未提取正文。遇到这些情况从课程目录重试或使用下列对应补课页。

### 19.2 按需补课｜LearnCpp

- 构建与作用域：[0.5 编译器、链接器与库](https://www.learncpp.com/cpp-tutorial/introduction-to-the-compiler-linker-and-libraries/)、[2.8 多文件](https://www.learncpp.com/cpp-tutorial/programs-with-multiple-code-files/)、[4.1 基础类型](https://www.learncpp.com/cpp-tutorial/introduction-to-fundamental-data-types/)、[1.4 初始化](https://www.learncpp.com/cpp-tutorial/variable-assignment-and-initialization/)、[2.5 局部作用域](https://www.learncpp.com/cpp-tutorial/introduction-to-local-scope/)，用于模块 0/6。
- Buffer 与 View：[Chapter 12 · Compound Types: References and Pointers（12.2 起）](https://www.learncpp.com/cpp-tutorial/value-categories-lvalues-and-rvalues/)、[14.9 构造函数](https://www.learncpp.com/cpp-tutorial/introduction-to-constructors/)、[15.4 析构函数](https://www.learncpp.com/cpp-tutorial/introduction-to-destructors/)、[16.2 std::vector](https://www.learncpp.com/cpp-tutorial/introduction-to-stdvector-and-list-constructors/)、[16.10 容量](https://www.learncpp.com/cpp-tutorial/stdvector-resizing-and-capacity/)、[Chapter 22 · Move Semantics and Smart Pointers（22.1 起）](https://www.learncpp.com/cpp-tutorial/introduction-to-smart-pointers-move-semantics/)，用于实验 C。
- 最小泛型用例：[11.6 Function templates](https://www.learncpp.com/cpp-tutorial/function-templates/)、[20.6 Lambda](https://www.learncpp.com/cpp-tutorial/introduction-to-lambdas-anonymous-functions/)、[20.7 Lambda captures](https://www.learncpp.com/cpp-tutorial/lambda-captures/)，用于实验 C 的 reference 和计时包装。

### 19.3 查询字典、工程规范与工具

- cppreference 按问题查询：[vector／迭代器失效](https://en.cppreference.com/w/cpp/container/vector)、[span](https://en.cppreference.com/w/cpp/container/span)、[unique_ptr](https://en.cppreference.com/w/cpp/memory/unique_ptr)、[shared_ptr](https://en.cppreference.com/w/cpp/memory/shared_ptr)、[move](https://en.cppreference.com/w/cpp/utility/move)、[string_view](https://en.cppreference.com/w/cpp/string/basic_string_view)、[steady_clock](https://en.cppreference.com/w/cpp/chrono/steady_clock)、[mutex](https://en.cppreference.com/w/cpp/thread/mutex)、[atomic](https://en.cppreference.com/w/cpp/atomic/atomic)、[对象生命周期](https://en.cppreference.com/w/cpp/language/lifetime)。
- C++ Core Guidelines：用 [R.1 RAII](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#r1-manage-resources-automatically-using-resource-handles-and-raii)、[C.20 默认操作](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#c20-if-you-can-avoid-defining-default-operations-do)、[F.24 借用序列接口](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#f24-use-a-spant-or-a-span_pt-to-designate-a-half-open-sequence)、[CP.2 避免数据竞争](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#cp2-avoid-data-races)审查实验 C。用 span 或非拥有指针表达借用，用值或独占句柄表达所有权转移。
- 工具随实验查阅：[CMake 官方教程](https://cmake.org/cmake/help/latest/guide/tutorial/index.html)（配置 target 和 CTest）、[ASan](https://clang.llvm.org/docs/AddressSanitizer.html)（隔离故障）、[UBSan](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html)（诊断构建）、[GDB](https://sourceware.org/gdb/current/onlinedocs/gdb.html/)（调用栈、断点）、[Compiler Explorer](https://godbolt.org/)（查看汇编）、[Google Benchmark](https://github.com/google/benchmark)（需要规范化测量时引入）。
- GitHub 选读： [changkun 教程](https://github.com/changkun/modern-cpp-tutorial)用于按主题补例，[AnthonyCalandra 特性速查](https://github.com/AnthonyCalandra/modern-cpp-features)用于语法回忆，[Federico Busato 课程讲义](https://github.com/federico-busato/Modern-CPP-Programming)用于专题复习。按与实验的相关性选用。

以上入口核验日期为 **2026-11-30（悉尼）**。

> [!tip] 资料原则
> 只按当前模块查阅，不通读所有材料。每学一个概念都必须落到代码、实验、闭卷解释或故障注入。

- 线性代数与微积分：图形化直觉材料 + 选读数学教材；
- NumPy：官方 User Guide、Broadcasting、Copies and Views、Array Interface；
- 体系结构：计算机体系结构入门材料、CPU 厂商文档、Linux `perf` 文档；
- 数值稳定性：数值计算教材相关章节、框架参考实现；
- 所有工具：以学习当月官方文档为准。

禁止行为：

- 收藏十套课程后再开始；
- 通读完数学教材再写代码；
- 复制 AI 代码后不运行测试；
- 没有 Baseline 就优化；
- 只截屏不保存原始数据；
- 只记录成功实验，不记录失败。

---

# 20. 一句话验收

> [!success] Stage 1 完成状态
> 给定一个张量计算，你能够解释它的数学含义、Shape、Dtype、NumPy 内存布局和 C++ 资源生命周期；能够预测数值或访问模式可能造成的问题；并能通过正确性测试、计时、硬件计数器和失败实验验证自己的判断。
