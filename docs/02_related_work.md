# 02 · 相关工作（Related Work）

- 文档状态：v1.0（2026-12-06）
- 写作原则：**只写已在官方页面核验的内容**；每条结论都能在 `literature/notes/` 找到对应笔记与出处。
- 论文正文只保留 0.5 页，本文件保留完整脉络与"我们与它的差别"。

## 1. 四条脉络

```text
(A) Harness 架构与演化        → 给出"运行时有哪些子系统"
(B) Skill 的架构与治理        → 给出"skill harnessing 应该有哪些职责"
(C) Skill 的形式化与运行时集成 → 给出"把 prose 变成机制"的技术路线
(D) Skill 的实证研究          → 给出"现实语料长什么样、有没有用、怎么演化"
                                    ↓
                        缺口：没有人测量"职责实际落在哪一层"
```

## 2. (A) Harness 架构与演化

**Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems**（arXiv:2609.00006）[HarnessEng]
对 11 个生产级 coding harness（Claude Code、Codex CLI、Gemini CLI、Mistral Vibe、OpenHands、Aider、Mini-SWE-Agent、Hermes、Pi、OpenCode、OpenClaw）做源码解剖，另加 Omnigent 作为 meta-harness 对照；给出七个子系统的最小/最大实现、13 条横切观察、29 个设计模式；发现约 400 万行代码中没有任何 runtime 引入通用 agentic framework，也没有用向量检索代码；`SKILL.md` 在采用度上超过 MCP（9/11 vs 8/11）；并提出"行为策略正从 prompt prose 迁移到 configuration"。

**与本研究的关系**：它提供了"运行时该有什么"的权威解剖，但**只看 Harness 侧源码**，看不到 Skill 侧写了什么、写了多少、写到什么强度。我们的 `HN` 六个工程面直接以它的子系统为参照，RQ2 的 `native/partial/absent` 对照也以它为基线。

**Harness Engineering for Agentic AI Coding Tools: An Exploratory Study**（arXiv:2602.14690）[Galster2026]
分析 Claude Code、Copilot、Cursor、Gemini、Codex 的 8 类配置机制，在 2,853 个 GitHub 仓库上统计采用情况：Context Files 占主导，`AGENTS.md` 成为跨工具标准；**Skills 与 Subagents 采用率低，且 Skills 主要依赖静态指令而非可执行脚本**。

**与本研究的关系**：这是最接近的实证工作，但它是**配置机制采用率**研究，不是职责归属研究；且其"Skills 主要靠静态指令"的观察正是我们 `INS` 与 `MEC` 之比的先导证据。我们的样本更大（400 vs 未抽样）、且做语义标注而非文件存在性统计。

## 3. (B) Skill 的架构与治理

**Harnessing Agent Skills: Architectural Patterns and a Reference Architecture for Skill-Mediated LLM Agents**（arXiv:2606.20631）[HarnessingSkills]
多声部文献综述（36 个工业系统 + 51 篇论文），归纳出 10 个 skill harnessing 模式，组织成四层参考架构（Supply Chain、Mediation、Execution Control、Evidence & Feedback）加两个横切基底；映射 8 个系统后发现前三层普遍实现，而 Evidence & Feedback 层 15 个评分中 14 个为部分实现或未建立。

**与本研究的关系**：这是**规范性**架构（应该怎么分层、权限判定与执行要分离），我们是**描述性**测量（现实中怎么分）。它指出 Evidence & Feedback 最弱——这正好预测我们的 `HN-EVID` 会呈现"高 INS、低 MEC"的形态，是我们 H3b/`BT1` 的理论依据。

## 4. (C) Skill 的形式化与运行时集成

**SIGIL: Compiling Agent Skills into Typed Harnesses**（Zenodo DOI 10.5281/zenodo.21499104）[SIGIL]
提出 Skill Compilation：把 prose skill 编译成可执行 harness，核心是 AG-IR（typed agentic IR），显式区分 **model-owned cognition** 与 **code-owned mechanism**。30 个 Skill、两代模型：prose 执行只完成自身要求的 56% 步骤，编译后 86%，完整走完流程的概率 2.3 倍，token 消耗 0.58 倍；且跨模型代际稳定（86% vs 56–68%）。

**与本研究的关系**：它证明了"证据等级"的**因果重要性**（机制化 → 合规率提升），但它的目标是"如何编译"，不回答"现实中哪些职责本来就该被编译走、占比多少"。我们借用它的 cognition/mechanism 二分作为证据等级的理论基础。

**Formal Skill: Programmable Runtime Skills for Efficient and Accurate LLM Agents**（arXiv:2605.19604）[FormalSkill]
把 skill 表示为 JSON metadata + action schema + 可靠 Python executor + hook 治理的控制逻辑 + skill-local runtime state，在 FairyClaw 运行时实现；在 Harness-Bench 上以显著更少 token 取得有竞争力的分数。

**与本研究的关系**：它把"workflow state、policy enforcement、completion discipline"从 skill 外移到运行时，正是我们 `HN-STATE`/`HN-EXEC`/`HN-EVID` 的工程化答案。我们的 `REQ` 等级可视为"这类原语的需求侧证据"。

**Skill VM: Write Once, Run Everywhere Efficiently**（SOSP '26，DOI 10.1145/3830418.3843874）[SkillVM]
分析 118,000 个 skill，提出面向可移植与高效执行的编译+运行时系统，最高 3.2× 加速、19–50× 延迟下降（code solidification）。

**与本研究的关系**：可移植性是本研究的 `BT4`（环境硬编码）的动机来源；但它关注执行效率，不关注职责归属。

## 5. (D) Skill 的实证研究

**SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks**（arXiv:2602.12670）[SkillsBench]
87 个任务、8 个领域、确定性 verifier；18 个 model-harness 配置配对评测：curated Skills 把平均通过率从 33.9% 提到 50.5%（+16.6pp，归一化增益 25.5%），各配置增益 +4.1 至 +25.7pp；"≤3 模块的聚焦 Skill 优于大而全的 bundle"。

**与本研究的关系**：它测"有没有用"，我们测"该放在哪"。它的"聚焦优于臃肿"可以被我们的混合职责指标解释，但**不能**用我们的数据去断言因果。

**How Agent Skills Evolve: A Large-Scale Empirical Study of Skills on GitHub**（arXiv:2611.04456）[HowSkillsEvolve]
84,200 个 skill、750,898 次 commit，人工构建组件/变更模式/演化动机三类分类法 + 自动标注流水线；发现可靠性在 skill 构成与变更中关注不足、演化集中在项目耦合型 skill、变更以增量丰富为主、冗余是实际维护问题。

**与本研究的关系**：它给了我们两个可直接对话的发现：**(i)** "可靠性关注不足" ↔ 我们的 `HN-EVID` 低 `MEC`；**(ii)** "项目耦合型" ↔ 我们的 `PC` 类与 `BT4`。差别是它按**演化**切片，我们按**职责层级**切片。

**GitSkills: A Dataset of Agent Skills on GitHub**（MSR '27，DOI 10.5281/zenodo.21875637）[GitSkills]
3,797,117 个 `SKILL.md`、1,877,981 条唯一内容、282,200 个仓库、195,841 个账号（2026-07 采集）；四表 SQLite；50.5% 文件是逐字复制；86.6% 唯一内容带有效 front matter；9.8% 位于 `.claude/skills/` 规范路径。

**与本研究的关系**：本研究的**唯一数据来源**。它只做描述统计与工具性发现（复用、语言、位置），没有语义/职责标注——这正是我们的增量。

## 6. 研究缺口（一句话版）

> 现有工作分别回答"Harness 有什么子系统"（A）、"skill harnessing 应该怎么分层"（B）、"怎么把 prose 变成机制"（C）、"Skill 有没有用/怎么演化"（D），
> **没有一个回答"现实中能力被放在哪一层、以什么证据强度放置、由此产生哪些边界张力"**——而这正是 RQ2。

## 7. 论文中的引用纪律

1. 每条引用必须能在原文找到对应句；笔记中标注"依据：§X / 摘要"。
2. 只引用 `literature/literature_matrix.csv` 中 `verification_status = verified` 的条目。
3. 不使用二手转述（"某某说……"）代替原文。
4. 自引第三人称（本阶段无自引）。
5. 论文 References 只保留正文实际引用的条目（`make check` 会检测孤立条目）。
