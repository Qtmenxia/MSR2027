# SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks

- **paper_id**：`skillsbench2026`
- **作者**：Xiangyi Li, Yimin Liu, Wenbo Chen, 等（arXiv 页面作者数 80+）
- **年份 / venue**：2026 / arXiv:2602.12670（cs.AI；v4，2026-06-14）
- **官方页面**：https://arxiv.org/abs/2602.12670
- **核验**：arXiv Atom API 元数据 + 官方摘要（2026-12-06）。**未读全文**。

## 1. 研究问题

Agent Skills 被快速采用，但**没有标准方法**衡量它们是否真的有用。如何测量？

## 2. 核心方法

**SkillsBench**：当前 87 个任务、8 个领域，配 curated Skills 与**确定性 verifier**；在 **18 个 model-harness 配置**上做匹配的 "no-Skills vs curated-Skills" 配对评测。

## 3. 主要结论（依据：官方摘要）

1. curated Skills 把平均通过率从 **33.9% 提到 50.5%**（+16.6pp；归一化增益 25.5%）。
2. 配置级增益范围 **+4.1 至 +25.7pp**。
3. **≤3 个模块的聚焦 Skill 优于更大或更全的 bundle**。
4. 带 Skills 的小模型可以追平不带 Skills 的大模型。

## 4. 与 Skill–Harness 边界的关系

- 它证明 Skill **有效**，从而让"该放哪一层"成为有意义的问题（若无效，边界讨论无价值）。
- "聚焦优于臃肿" 与我们的**混合职责**指标直接对话：一个同时承担 HN+SK+TL+PC 的 skill 就是"臃肿"的一种形态。
- 但它只测效用，**不测职责归属**；也不能回答"这个 Skill 里的哪部分本属于 harness"。

## 5. 已经解决的问题

- 建立了 Skill 效用的配对评测范式（no-skill vs with-skill、确定性 verifier）。
- 给出跨 18 个配置的效应量范围。
- 发现"聚焦优于全量"这一设计规律。

## 6. 尚未解决的问题

- 87 个任务、curated skills：生态代表性有限。
- verifier 覆盖的是任务结果，不是 skill 内部结构。
- 不解释"为什么有效"——是知识、是流程、还是隐含的运行时补偿？

## 7. 可借鉴的定义、方法和指标

| 借鉴点 | 用法 |
|---|---|
| 配对设计（no-skill / with-skill） | 论证"必须区分职责层级"的动机 |
| +16.6pp | Introduction 中说明 Skill 的重要性 |
| "≤3 模块" 的聚焦效应 | 与混合职责指标对照 |
| 确定性 verifier | `HN-EVID` 的"可验证证据"参照 |
