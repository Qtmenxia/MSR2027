# Harnessing Agent Skills: Architectural Patterns and a Reference Architecture for Skill-Mediated LLM Agents

- **paper_id**：`harnessingskills2026`
- **作者**：Boming Xia, Liming Zhu, Zhenchang Xing, Qinghua Lu, Dino Sejdinovic, Xiwei Xu
- **年份 / venue**：2026 / arXiv:2606.20631（cs.AI；v2，2026-11-02）
- **官方页面**：https://arxiv.org/abs/2606.20631
- **核验**：arXiv Atom API 元数据 + 官方摘要（2026-12-06）。**未读全文**。

## 1. 研究问题

在 agent harness 内部，"skill harnessing"由哪些架构职责构成——哪些 skill 进入一次运行、它们能引发哪些动作、它们的使用如何被记录并反馈到修订？

## 2. 核心方法

多声部文献综述（multivocal literature review）：36 个工业界系统 + 51 篇学术论文 → 归纳为模式 → 由模式、来源证据与架构推理**导出参考架构** → 用 8 个系统做映射评估，并在 Deep Agents 与 Hermes Agent 中实际应用。

## 3. 主要结论（依据：官方摘要）

1. **10 个模式**，覆盖：skill 供给与激活、skill 声明与执行授权、skill 使用的验证与记录、运行证据反馈到修复与受治理的修订。
2. **四层参考架构**：Supply Chain、Mediation、Execution Control、Evidence & Feedback；加两个横切基底。关键设计原则：**权限判定与执行分离**；持久修订必须经过 acceptance。
3. 映射 8 个系统：前三层普遍落地；**Evidence & Feedback 层 15 个评分中 14 个为部分实现或未建立**。
4. 在两个真实系统中应用后，把要求变成检查，暴露了两类缺陷：绕过文件工具规则的 shell 路径、preview–apply 不一致。

## 4. 与 Skill–Harness 边界的关系

- 这是与本研究**最同构**的规范性框架：它说"应该有哪些 skill harnessing 职责"，我们说"现实中这些职责被放在哪一层"。
- "Evidence & Feedback 最弱"直接支撑我们的预期：`HN-EVID` 会呈现高 `INS`、低 `MEC`（即 BT1 高发）。
- "权限判定与执行分离"为我们的 `HN-EXEC`/`HN-TOOL` 划分提供理论依据。

## 5. 已经解决的问题

skill harnessing 的职责清单、四层架构、模式目录、"权限判定与执行分离"原则、用架构把要求转成检查的方法。

## 6. 尚未解决的问题

- 全部是**规范性**（should），没有在真实语料上测量**实然**分布（多少 skill 真的这么写）。
- 8 个系统的映射是定性评分，不是可复现的定量指标。
- 不涉及"同一职责在 Skill 层与 Harness 层重复实现"的规模。

## 7. 可借鉴的定义、方法和指标

| 借鉴点 | 用法 |
|---|---|
| 四层（Supply Chain / Mediation / Execution Control / Evidence & Feedback） | 与我们的 `HN` 六子类做对照表，写进 `03` §7 |
| "Evidence & Feedback 最弱" | RQ2 的先验与 Discussion 的对话点 |
| 权限判定 vs 执行分离 | `HN-TOOL` 与 `HN-EXEC` 的区分依据 |
| "requirements → checks" | 我们 BT1/BT3 的判定思路 |
