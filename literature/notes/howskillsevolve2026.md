# How Agent Skills Evolve: A Large-Scale Empirical Study of Skills on GitHub

- **paper_id**：`howskillsevolve2026`
- **作者**：Jinjun Huang, Jialun Cao, Junxiao Han, Zhonghao Jiang, Shing-Chi Cheung, Zhongxin Liu
- **年份 / venue**：2026 / arXiv:2611.04456（cs.SE）
- **官方页面**：https://arxiv.org/abs/2611.04456
- **核验**：arXiv Atom API 元数据 + 官方摘要（2026-12-06）。**未读全文**。

## 1. 研究问题

Skill 如何被创建与演化？现有研究只看静态快照，缺少对真实仓库中演化模式与动机的理解。

## 2. 核心方法

大规模实证：**84,200 个 skill、750,898 次 commit**；人工构建三个分类法（skill 组件、变更模式、演化动机）；构建自动标注流水线在大规模上标注变更；定量分析构成与创建后演化频率 + 定性评估被修改组件、变更模式与动机。

## 3. 主要结论（依据：官方摘要，5 条 implications）

1. **可靠性**在 skill 构成与变更中关注不足 → 需要"执行契约"式 skill 设计（含验证与恢复机制）。
2. 演化集中在**项目耦合**（project-coupled）的 skill → 需要即时更新机制。
3. 变更模式以**增量丰富与精炼**为主 → 需要模式引导的 skill 增强器。
4. **冗余**是实际维护问题 → 需要上下文高效的表示。
5. 以安全为动机的变更**降低风险有限** → 需要 skill 回归测试。

## 4. 与 Skill–Harness 边界的关系

- 结论 1（可靠性关注不足）↔ 我们的 `HN-EVID` 预期低 `MEC`、高 `BT1`。
- 结论 2（项目耦合）↔ 我们的 `PC` 类与 `BT4`。
- 结论 4（冗余）↔ 我们的"混合职责 / 一个 skill 干太多层"的问题。
- 差别：它按**演化时间**切片，我们按**职责层级**切片；两者互补。

## 5. 已经解决的问题

- 首个大规模 skill 演化研究（8.4 万 skill / 75 万 commit）。
- 给出组件、变更模式、动机三类可复用分类法。
- 指出可靠性、冗余、安全回归三个实际缺口。

## 6. 尚未解决的问题

- 演化动机分类里没有"职责边界"维度（为什么把某职责写进 skill 而不是让 harness 提供？）。
- 静态仓库挖掘，无运行证据。
- 不测量"职责在层间的迁移"。

## 7. 可借鉴的定义、方法和指标

| 借鉴点 | 用法 |
|---|---|
| 组件分类法 | 与我们 `class` 维度对照，说明分类维度不同 |
| "execution-contract skill design" | 支撑 `REQ` 等级的存在必要性 |
| 项目耦合型 skill | `PC` 类的现实证据 |
| 自动标注 + 人工分类法 | 我们的 LLM 预标注 + 人工复核策略参照 |
