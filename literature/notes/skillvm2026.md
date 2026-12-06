# Skill VM: Write Once, Run Everywhere Efficiently

- **paper_id**：`skillvm2026`
- **作者**：Le Chen, Er-Hu Feng, Yu-Bin Xia, Hai-Bo Chen
- **年份 / venue**：2026 / Proceedings of the ACM SIGOPS 32nd Symposium on Operating Systems Principles（SOSP '26），2026-09-28
- **DOI**：10.1145/3830418.3843874
- **官方页面**：https://doi.org/10.1145/3830418.3843874
- **核验**：Semantic Scholar 记录 + DOI（2026-12-06）。**未读全文**；结论依据 Semantic Scholar 摘要/TLDR 与 DOI 元数据。

## 1. 研究问题

Skill 如何在不同的 harness/运行时之间**可移植**地执行，同时保持效率？

## 2. 核心方法

分析 **118,000** 个 skill；提出 **SkillVM**——面向可移植、高效 skill 执行的编译与运行时系统；用 **code solidification** 降低重复解释开销。

## 3. 主要结论（依据：Semantic Scholar TLDR）

1. 通过增强并行，最高 **3.2×** 加速。
2. 通过 code solidification，延迟降低 **19–50×**。

## 4. 与 Skill–Harness 边界的关系

- "write once, run everywhere" 的诉求，正是本研究 `BT4`（环境硬编码）与 `scope` 维度（S1/S2 工具/项目特定 vs S3/S4 通用）的动机。
- 它也说明：Skill 目前**绑定**具体运行时环境，才需要一层 VM 来抹平——这是"职责错位"的工程后果之一。
- 但它是系统论文：关注执行效率，不关注职责归属。

## 5. 已经解决的问题

- 证明 skill 的跨运行时执行可以被系统化，并大幅降低延迟。
- 给出大规模（118k）skill 的语料规模证据。

## 6. 尚未解决的问题

- 不分析 skill 内容中职责的层级分布。
- 不回答"哪些部分本应由 harness 原生提供，而不是被 VM 模拟"。
- 可移植性的收益与职责边界的关系未讨论。

## 7. 可借鉴的定义、方法和指标

| 借鉴点 | 用法 |
|---|---|
| 118,000 skills 的规模证据 | Method 中说明"skill 已是大规模制品" |
| code solidification | Discussion 中"机制化"的另一种形态 |
| 可移植性 | `BT4` 与 `scope` 维度的定义依据 |
| 19–50× 延迟 | 说明"每轮重建控制流"的代价（与 SIGIL 呼应） |
