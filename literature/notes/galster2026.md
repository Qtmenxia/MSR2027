# Harness Engineering for Agentic AI Coding Tools: An Exploratory Study

- **paper_id**：`galster2026`
- **作者**：Matthias Galster, Seyedmoein Mohsenimofidi, Jai Lal Lulla, Muhammad Auwal Abubakar, Christoph Treude, Sebastian Baltes
- **年份 / venue**：2026 / arXiv:2602.14690（cs.SE；基于 AIware 2026 论文 "Configuring Agentic AI Coding Tools: An Exploratory Study"）
- **官方页面**：https://arxiv.org/abs/2602.14690
- **核验**：arXiv Atom API 元数据 + 官方摘要（2026-12-06）。**未读全文**。

## 1. 研究问题

开发者如何通过版本化的仓库级制品（Markdown / JSON）配置 agentic coding 工具？哪些机制被采用、如何采用？

## 2. 核心方法

覆盖 Claude Code、GitHub Copilot、Cursor、Gemini、Codex；识别 **8 类配置机制**（从静态上下文到可执行与外部集成）；在 **2,853 个 GitHub 仓库**上做实证，重点分析 Context Files、Skills、Subagents。

## 3. 主要结论（依据：官方摘要）

1. **Context Files 主导**配置格局，且常是仓库里唯一的机制；`AGENTS.md` 成为跨工具的互操作标准。
2. **很少**仓库采用 Skills 与 Subagents 等高级机制。
3. Skills **主要依赖静态指令**，而非可执行脚本。
4. 不同工具形成不同配置实践；Claude Code 用户使用的机制范围最广。

## 4. 与 Skill–Harness 边界的关系

- 这是最接近本研究的实证工作，但它是**配置机制采用率**研究，不是**内容语义**研究。
- 结论 3 是本研究的**先导证据**：Skills 主要靠静态指令 → 我们预期 `INS` 远多于 `MEC`。
- 结论 1（Context Files 主导）提示：职责可能被"堆在 context 文件"而不是分层放置——这为我们的 `PC` 类与 `HN-CTX` 交叉提供背景。

## 5. 已经解决的问题

- 给出 5 个主流工具的 8 类配置机制清单。
- 在大样本（2,853 repos）上量化采用率。
- 指出 `AGENTS.md` 的标准化地位。

## 6. 尚未解决的问题

- 只看"文件是否存在/是否被提及"，不看 skill 内部写了什么职责。
- 不测量静态指令 vs 可执行脚本的**内容比例**（我们的 `INS/MEC`）。
- 不做证据等级与边界张力分析。

## 7. 可借鉴的定义、方法和指标

| 借鉴点 | 用法 |
|---|---|
| 8 类配置机制 | Related Work 的分类框架 |
| "Skills 主要靠静态指令" | RQ2 的先验与 Discussion 对照 |
| 2,853 repos 的采用率 | 说明"存在性统计"与"语义统计"的差别 |
| AGENTS.md 互操作 | `HN-CTX` 的现实例子 |
