# SIGIL: Compiling Agent Skills into Typed Harnesses

- **paper_id**：`sigil2026`
- **作者**：Jayanaka Dantanarayana, Savini Kashmira, Lingjia Tang, Jason Mars（University of Michigan）
- **年份**：2026（v1，2026-07-22）
- **venue**：Zenodo conference paper（CC-BY-4.0）
- **DOI**：10.5281/zenodo.21499104
- **官方页面**：https://zenodo.org/records/21499104
- **核验**：Zenodo 记录页元数据 + 官方摘要（2026-12-06）。**未读 PDF 全文**。

## 1. 研究问题

Skill 是"被运行时描述、但没有被编码进运行时"的 prose 过程；模型每次运行都要重建控制流，可能跳过强制的验证步骤。能否把 prose skill 编译成可执行 harness，同时保留 prose 的易写性？

## 2. 核心方法

**Skill Compilation**：把 prose skill 编译成 executable harness，核心是 **AG-IR**——一种类型化的 agentic 中间表示，显式分离 **model-owned cognition** 与 **code-owned mechanism**。在 SIGIL 中实现；评测 30 个 skill × 两代模型。

## 3. 主要结论（依据：官方摘要）

1. prose agent 平均只完成其自身 skill 所要求的 **56%** 步骤——即使产物通过了输出检查。
2. 编译后的 harness 完成 **86%** 的强制步骤，完整走完流程的概率是 **2.3 倍**，token 消耗只有 **0.58 倍**。
3. 效果**与模型无关**：编译 harness 跨两代模型保持 86%，而 prose 执行在 56%–68% 之间波动。

## 4. 与 Skill–Harness 边界的关系

- 提供了"证据等级"为何重要的**因果证据**：`INS`（prose 要求）与 `MEC`（机制）之间的差距是可测的行为落差。
- AG-IR 的 cognition/mechanism 二分，正是我们 `MEN→INS→MEC→REQ` 阶梯的理论来源。
- 但它回答"如何编译"，不回答"现实中多少职责本来就该被编译走"——那个比例是本研究的 RQ2。

## 5. 已经解决的问题

- 证明 skill 的"机制化"能显著提升步骤合规率与完成率，且跨模型稳定。
- 给出一种可行的 IR 设计（类型化、分离认知与机制）。
- 证明 token 成本可以同时下降。

## 6. 尚未解决的问题

- 只有 30 个 skill、单一系统（SIGIL），外部效度有限。
- "强制步骤"由作者定义，指标本身未被独立验证。
- 不做语料级统计：不知道真实 skill 群体中 `INS`/`MEC` 的分布。
- 不讨论"哪些职责不属于 skill"这一架构问题。

## 7. 可借鉴的定义、方法和指标

| 借鉴点 | 用法 |
|---|---|
| "described but not encoded" | `docs/03` §1 的问题陈述 |
| model-owned cognition vs code-owned mechanism | 证据等级阶梯的理论基础 |
| step-compliance（56% vs 86%） | Discussion 中量化"只说不做"的代价 |
| token 0.58× | 说明机制化不是"更重"，反而是"更省" |
