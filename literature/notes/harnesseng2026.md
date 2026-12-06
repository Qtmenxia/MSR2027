# Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents

- **paper_id**：`harnesseng2026`
- **作者**：Paul Barbaste, Tristan Darrigol, Germain Vu, Tom Wiltberger
- **年份 / venue**：2026 / arXiv:2609.00006（cs.SE；83 页；标注 "Second, substantially expanded edition of an April 2026 study"）
- **官方页面**：https://arxiv.org/abs/2609.00006
- **核验**：arXiv Atom API 元数据 + 官方摘要（2026-12-06）。**未读全文**（83 页），以下结论均出自摘要，正文细节待读。

## 1. 研究问题

什么是 agent harness？它由哪些规范子系统构成？生产级 coding harness 如何演化？

## 2. 核心方法

对 11 个生产级 coding harness（Claude Code、Codex CLI、Gemini CLI、Mistral Vibe、OpenHands、Aider、Mini-SWE-Agent、Hermes、Pi、OpenCode、OpenClaw）做**源码解剖**，另加 Omnigent（首个 meta-harness）作对照。给出七个子系统的"最小实现/最大实现"，产出 13 条横切观察与 29 个复用设计模式；并对原始 8 个系统做"重新钉版本"的受控纵向比较（同一批 harness 跨一个季度 diff）。

## 3. 主要结论（依据：官方摘要）

1. 定义的提出："an agent is a model plus a harness"；harness 负责 loop、tools、context management、safety controls、orchestration、extension surfaces。
2. 约 400 万行 Python/TypeScript/Rust 中，**没有任何** agent runtime 引入通用 agentic framework，也**没有**用向量嵌入检索代码——领域跑在手写异步循环 + 确定性检索上。
3. `SKILL.md` 在采用度上**超过 MCP**（9/11 vs 8/11）；ACP 在 6 个系统中出现，并带来第三个角色：**harness hosting**。
4. 跨季度 diff 显示：收敛变成模仿，**行为策略正从 prompt prose 迁移到 configuration**。
5. 结语给出 18 条设计建议与 90 行最小可用 harness 脚手架。

## 4. 与 Skill–Harness 边界的关系

- 提供"运行时该有什么"的权威解剖，是我们 `HN` 六个工程面的参照系。
- "策略从 prose 迁移到 configuration" 是对本研究最直接的**宏观证据**：它说的正是"职责从 Skill 层移向 Harness 层"。
- 但它**只看 Harness 侧源码**，看不到 Skill 侧写了什么、写了多少、写到什么强度——这正是本研究的位置。

## 5. 已经解决的问题

Harness 的子系统划分、最小/最大实现、设计模式目录、跨系统共性（不用框架、不用向量检索）、采用度排序。

## 6. 尚未解决的问题

- Skill 内容中**有多少**职责其实是 Harness 的？没有 Skill 侧语料统计。
- "SKILL.md 超过 MCP" 只说明采用广度，不说明职责深度。
- 11 个系统的抽样非随机，且是源码静态分析，无运行时行为证据。

## 7. 可借鉴的定义、方法和指标

| 借鉴点 | 用法 |
|---|---|
| "model + harness" 定义 | `docs/03` §1 的 Harness 定义 |
| 扩展面（SKILL.md/MCP/ACP） | `HN-TOOL` 子类的依据；RQ2 的"交叉位置" |
| 七子系统（摘要列出 6 个规范面） | 我们重划为 6 个 `HN` 工程面，并保留逐项映射表（M4 维护） |
| "prose → configuration" | Discussion 的宏观解释框架 |
| 29 个设计模式 | 解释 BT2（影子实现）时引用 |
