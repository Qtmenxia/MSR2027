# 论文精读提取：Skill–Harness 职责边界（Capability Placement）

> 提取依据 rubric：`lit_review_rubric.md`（M/C/D/R/P/L/O 编号）。所有引语保留英文原文，附 `(Sec X.Y)` / `(Table N)` 位置。证据来源：两篇论文的 arXiv HTML 全文 + PDF 全文提取（已下载到本目录 `paper1_2609.pdf/.txt`、`paper2_2606.pdf/.txt` 供核对）。

---

# 论文一：Harness Engineering

## M1 元信息
- **标题**：Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems
- **作者**：Paul Barbaste（Lead / corresponding，Inclusive Brains & Wavestone AI Lab）、Tristan Darrigol、Germain Vu、Tom Wiltberger（Wavestone AI Lab）
- **年份 / venue**：July 2026；arXiv 预印本 `arXiv:2609.00006v1 [cs.SE]`，15 Jul 2026（License CC BY 4.0）。未显示正式会议录用。
- **链接**：HTML 全文 `https://arxiv.org/html/2609.00006`；摘要 `https://arxiv.org/abs/2609.00006`。

## M2 论文类型
架构/系统论文 + 大规模实证（源码级对比研究）：对 11 个生产级 coding harness（加 1 个 meta-harness 对照点 Omnigent）做源码解剖，不做 benchmark 排名；含一个季度的纵向 source-diff。

## C1 研究问题
- 为 "harness engineering" 这一新兴学科建立首个基于生产源码的参考解剖："what a harness actually is, what it is made of, and how the field's leading implementations differ"（Sec 1 Intro）。
- 核心问题是工程决策层面："how the loop is structured, how tools are defined and sandboxed, how safety is enforced, how context is rationed"（Sec 1）。
- 并追问类别走向："Nor does any of it ask where the category itself is heading."（Sec 1）→ 引出 platform-turn 论题。

## C2 核心方法 / 技术路线
- 源码阅读（source-code anatomy），把 11+1 个系统钉在 2026 年 7 月 release tag/commit；其中 8 个保留 4 月快照做纵向 diff（Sec 4）。
- 以 **七个子系统**（Sec 2.3 Table 1）为分析维度 D1–D7（Sec 4.2）逐系统解剖；产出 13 条 cross-cutting observations + 29 个 recurring design patterns（Sec 13）+ 18 条 design recommendations（Sec 16）+ 90 行 MVH scaffold。

## C3 主要发现 / 结论
- 七大子系统解剖 + minimal/maximal 实现谱系（Sec 2.3 Table 1）。
- 两个经三重语料扩张仍成立的 "absence"：无任何 harness 运行时 import 通用 agentic 框架（LangChain 等）；无任何系统用 vector embedding 做代码检索，全部用确定性检索（ripgrep/tree-sitter/glob/Markdown context）（Abstract；Sec 13.2；Observation 9）。
- 扩展性标准收敛：**SKILL.md skills 采纳率 9/11 超过 MCP 的 8/11**（Abstract；Sec 12.5 Observation 8）。
- 纵向发现：convergence 变成 imitation；"behavioral policy migrates from prompt prose to configuration"（Abstract；Sec 14.5）。
- 主论题：2026 上半年 coding harness 完成了从 tool 到 **platform** 的转向（Sec 14，Observation 12）。

---

## D1 该论文如何定义 **Skill**？把哪些职责归给 Skill？
- 定义（功能性）："skills standardize how an agent packages a unit of expertise into a discoverable directory (instructions, optional scripts, optional tool whitelists, metadata) that can be dropped into a project or user home and picked up by the agent at discovery time." （Sec 12.5）
- 与 MCP 的层区分："MCP standardizes how an agent talks to an external tool process; skills are a file-system convention for packaging an instruction-plus-script bundle the agent reads directly." （Sec 12.5，"Skills versus MCP: the tie has broken"）
- 格式收敛："a directory named after the skill, containing a SKILL.md file with YAML frontmatter (at minimum a name and description, often with optional fields like paths, requires, or user-invocable)" （Sec 12.5）。
- 把 skill 视为 "declarative program"："A skill is, functionally, a program written for an LLM runtime rather than for a CPU runtime. It declares what the agent should do (SKILL.md body), when it should activate (paths frontmatter in Claude Code, PathTrigger rules in OpenHands, requires in OpenClaw), and what tools it may use." （Sec 14.1 Signal 1）
- 归给 Skill 的职责：**封装领域知识/工作流/过程配方（capability templates）**、声明激活条件（paths/requires/triggers）、声明工具白名单（allowed-tools / tool whitelists）、可选 helper scripts、作为 agent 可自创的能力包（agent-authored skills，Sec 12.5 "Skills grow a supply chain—and authors"）。

## D2 该论文如何定义 **Harness**？把哪些职责归给 Harness？
- 一行定义（Sec 2.1，斜体强调，全文最核心定义句）：
  > "An agent is a model plus a harness. The harness is everything except the model: the runtime that couples an LLM to the world—its loop, its tools, its context, its safety controls, its orchestration, and its extension surfaces. Harness engineering is the discipline of designing and evolving that runtime." （Sec 2.1）
- 摘要同义表述："the runtime that couples an LLM to the world through a loop, tools, context management, safety controls, orchestration, and extension surfaces." （Abstract）
- 采纳 Macedo 的操作性定义核心："the layer that wraps a language model and turns it into an agent able to act on a repository" （Sec 2.1）。
- 归给 Harness 的职责 = **七个子系统**（Sec 2.3，Table 1，Fig 1）：
  1. **Agent loop**："Alternates inference with action execution; owns stop conditions and failure recovery"（Sec 6）
  2. **LLM integration**：provider 协议、prompt 装配、缓存/thinking/routing（Sec 7）
  3. **Tools & actions**："Defines and executes what the agent can do, file editing above all"（Sec 8）
  4. **Memory & context**：上下文窗口配给、跨 turn/session 持久化（Sec 9）
  5. **Safety & permissions**："Decides what runs, what asks, what is forbidden; isolates execution"（Sec 10）
  6. **Orchestration**：spawn/coordinate sub-agents、连接其他 agent（Sec 11）
  7. **Extensibility**："Lets users and ecosystems add capability: config, hooks, skills, plugins, MCP"（Sec 12）
- 另有两个 cross-cutting surface：interface layer（TUI/CLI/IDE/SDK/server）与 session substrate（transcripts/persistence/resume/fork）（Sec 2.3 末段）。
- 边界澄清（Sec 2.2 "What a Harness Is Not"）：harness ≠ scaffold（scaffold=结构代码，harness=shipped runtime artifact）；≠ agentic framework（framework 是 import 的库，harness 是 work inside 的 runtime）；≠ evaluation harness；≠ orchestrator/meta-harness（"implements no editing loop of its own"）。

## D3 Skill 与 Harness 之间的交互方式
- **发现/加载**：deferred loading 为主导模式——"eight of the nine adopters now load only skill metadata eagerly and fetch bodies on demand—via a dedicated tool (SkillTool, ActivateSkill, skill, OpenHands's invoke_skill), via $-mention and implicit-invocation detection (Codex), via a three-tier disclosure chain (Hermes), or ... via the ordinary read tool against an XML index (Pi)" （Sec 12.5 "Deferred loading as the dominant pattern"）。
- **激活/门控**：conditional activation——"Claude Code's paths frontmatter activates a skill when the model touches matching files ... OpenHands ... PathTrigger rules injected on file-touch ... OpenClaw's skills declare runtime requirements (binaries on PATH, environment variables, OS family) and are filtered at load time" （Sec 12.5 "Gating and conditional activation"）。
- **派发**：skill 通过专用 tool 调用派发给 agent；MCP prompts 与 skill 去重（Claude Code "MCP prompts dedup'd via uniqBy on name"，Table 10）。
- **hook 注入**：skill 可注册 lifecycle hooks——"Codex ships hooks ... OpenHands wires pre_tool_use/post_tool_use/stop hooks into Agent.step(), with an agent allowed as a hook handler"；skill-carried 限制如 "Claude Code's disallowed-tools removes tools for the invoking turn"（Sec 14.1 Signal 2；Table 11 Policy-as-Code）。
- **供应链/分发**：registries、trust tiers、quarantine、agent-authored skills（Sec 12.5 "Skills grow a supply chain—and authors"；Observation 8）。

## D4 执行主体：每类能力由谁执行？
论文未用一个统一表格显式标注 "LLM 判断 vs 确定性代码 vs 外部 Tool"，但各章明确区分：
- **模型判断**：task completion / 智能本身在 model——"The model supplies the intelligence; the harness turns that intelligence into work"（Sec 1 Intro）；"the model shapes the agent"（Sec 15.4）。
- **确定性代码（harness runtime）**：loop、stop conditions、failure recovery、safety enforcement、sandbox、context compaction、permission decision 都是 harness 的确定性职责（Table 1；Sec 6/9/10）。例如 "Outer Verification Loop: Scaffold-level judge/guard validating completion, outside the turn loop"（Table 12）。
- **外部 Tool/Action**：Tools & actions 子系统定义并执行 agent 能做什么（Sec 8）；MCP 是 "an agent to talk to a separately running process that exposes tools"（Sec 12.5）。
- **政策执行位置的显式判断**：Rec 11 建议 "codify safety rules as data or dedicated policy files rather than as imperative code"（Sec 16.6）——即把规则从命令式代码迁移到可审计的配置/数据。

---

## R1 运行时控制机制（落在 Skill 侧还是 Harness 侧）
> 标注：①仅提及 ②要求 Agent 执行 ③提供实际脚本/代码实现 ④要求运行时保证某执行不变量。本研究是源码描述性研究，故多数为 ①（描述观察到的实现）/③（给出系统中的实际实现），不要求 "Agent 执行"。

| 机制 | 落侧 | 等级 | 证据 |
|---|---|---|---|
| Tool Dispatch / 工具调用编排 | Harness（Tools & actions 子系统 + Agent loop） | ③ | Sec 8（deferred tool loading、Claude Code 43 tools、Codex V8-executed code）；Sec 6 loop |
| State / Checkpoint | Harness（Memory & context + session substrate） | ③ | Table 11 "Turn-Level Checkpoint"（Mistral Vibe / OpenCode / Hermes / Pi）；Sec 9 |
| Recovery / 重试与错误恢复 | Harness（Agent loop "owns stop conditions and failure recovery"） | ③ | Table 11 "Stuck Detection"（OpenHands/Gemini/Hermes/OpenCode/Mini-SWE）、"Reflection Loop"；Table 1 minimal form "failure recovery" |
| Permission / Sandbox | Harness（Safety & permissions 子系统） | ③④ | Sec 10 全章；Codex 四层权限栈+OS sandbox；Table 11 "Policy-as-Code"；④ "Hermes ... twelve hardline patterns survive –yolo, with the bypass flag frozen at module import"（Sec 16.6 Rec 11） |
| Trace / Observability | Harness（event sourcing / session substrate） | ③ | Table 11 "Event Sourcing"（OpenHands/Pi/OpenCode）；session substrate（Sec 2.3） |
| Context / Memory | Harness（Memory & context 子系统） | ③ | Sec 9 全章；Table 12 "Agent-Maintained Memory"（Codex/Gemini） |
| Completion Verification | Harness（loop 之外的 scaffold-level guard） | ③④ | Table 12 "Outer Verification Loop"（OpenHands /goal judge + critics；Hermes verify-on-stop）——④ 运行时保证完成不变量 |
| Skill 激活/门控 | Skill 声明（paths/requires）+ Harness 执行过滤 | ③ | Sec 12.5 "Gating and conditional activation" |

> 注：本论文的 R1 视角是 "harness 各子系统承担这些机制"，Skill 侧主要贡献声明（activation condition、tool whitelist），实际执行落在 harness。这本身就是一条 capability placement 信号。

---

## P1 是否显式讨论 "某项能力应该放在哪里"（Harness-native / Skill-native / Tool / Project Config）？
**是，显式讨论。** 证据链：
1. **最直接的 placement 建议**（Sec 16.8 Recommendation 14，全文对本研究最关键的一句）：
   > "Use Skills for capability templates (workflows, domain knowledge, procedural recipes) and MCP for external integrations (Slack, databases, internal APIs)—in that order of priority." （Sec 16.8 Rec 14）
   ——明确把能力划到 Skill（capability templates）vs MCP/Tool（external integrations）。
2. **Skill vs Tool（MCP）的层归属**："MCP standardizes how an agent talks to an external tool process; skills standardize how an agent packages a unit of expertise into a discoverable directory" （Sec 12.5）——Skills 9/11 vs MCP 8/11。
3. **Harness 子系统归属**：七个子系统（Sec 2.3 Table 1）把 loop/tools/context/safety/orchestration/extensibility 明确划为 harness-native。
4. **Config（Project Config）作为政策落点**："behavioral policy is moving from the prompt (where the model reads it) to configuration (where the platform enforces it)" （Sec 14.5 "Policy migrated out of prose"）；Rec 11 "codify safety rules as data or dedicated policy files rather than as imperative code" （Sec 16.6）。
5. **Prompt（prose）vs Scaffold（结构代码）的能力划分**：Sec 15.5 scaffold–capability frontier；Axis 5 "Scaffold Complexity vs. Model Capability"："Production systems invest in scaffolding not because models need it for task completion, but because users need it for safety, reliability, and workflow integration." （Sec 13.4 Axis 5 / 15.2）——task completion 归 model，operational concerns 归 scaffold。
6. 但论文**没有**用一个统一矩阵把所有能力显式分到 {Harness-native, Skill-native, Tool, Project Config} 四象限；它是通过子系统解剖 + 几条 recommendation 分散表达的。

## P2 是否讨论 Skill 与 Harness 之间的能力迁移 / 职责重分配？
**是，显式讨论（且是本论文最有价值的发现之一）。** 核心证据：
- **"Policy migrated out of prose"**（Sec 14.5，Observation 3）——行为政策从 prompt prose 迁移到 configuration：
  > "As models internalize norms and harnesses grow governance surfaces, behavioral policy is moving from the prompt (where the model reads it) to configuration (where the platform enforces it)." （Sec 14.5）
  例子："Codex's newest model prompts dropped the no-commit and anti-gold-plating rules in favor of feature flags; Mistral Vibe deleted its 'Never Commit' hard rule and re-founded its prompt on a seven-level precedence contract" （Sec 14.5）。
- **Harness–Framework Merger**（Sec 14.2）——框架与 harness 双向趋同，能力在 artifact 类别间迁移：harness 变成可 import 的 SDK，framework 厂商开始 ship harness（Deep Agents、Pydantic AI Harness、Strands harness-sdk）；"The twin absence ... gets its historical resolution: harnesses did not adopt the frameworks; they replaced them, became importable themselves" （Sec 14.2）。
- **Convergence became imitation**（Sec 14.5）——跨 harness 的能力/词汇迁移："Codex adopted Claude Code's hook event vocabulary verbatim ... OpenHands adopted Claude Code's plugin manifest format ... OpenCode reads Claude Code's skills directory" （Sec 14.5）。
- **Agent-authored skills**（Sec 12.5）——能力从运行时轨迹迁移到 skill 包："skills have acquired non-human authors: Hermes's background-review agent creates and patches skills from completed tasks ... Gemini CLI's extraction sub-agent mines sessions into skill patches" （Sec 12.5）。

## P3 三对边界的划分
- **确定性机制 vs 模型判断**：明确划分。模型 = 智能（task completion 由模型完成）；harness = 确定性运行时机制（safety/recovery/context/sandbox/permission 都是 scaffold 代码，不依赖模型判断）。Sec 15.2："benchmarks measure only a narrow slice ... Production systems invest heavily in things that benchmarks do not reward: Safety ... Extensibility ... Robustness ... Cost management"——这些是确定性 scaffold 投入。Rec 11 要求安全规则 "as data or dedicated policy files rather than as imperative code"（Sec 16.6）。Sec 15.5 frontier：operational concerns 归 scaffold，completion rate 归 model。
- **运行时职责 vs 任务流程**：论文注意到二者边界正在**消失**而非清晰划分——"Signal 3: The disappearing boundary between tool and workflow ... The agent loop is the workflow engine: Claude Code's coordinator phases, Codex's update_plan tool and /goal workflows, OpenHands's judge-audited goal loop. When the developer types a task and the agent spawns sub-agents, dispatches tools, manages context, and produces the result, the CLI has subsumed the role of the build system, the task runner, and the IDE." （Sec 14.1 Signal 3）——即 harness 运行时把任务流程也吞进来了。
- **通用能力 vs 项目专属能力**：有 scope 分层但未上升为原则。Skills 有 built-in / user / project 多 scope（Table 10：workspace > user > built-in 等 precedence；Sec 12.5）；JIT repo context 自动发现 project / user / extension 多 scope 的 Markdown 文件（Sec 16.5 Rec 6："Auto-discover hierarchical Markdown context files at project, user, and extension scopes"）；MDM/enterprise governance 层在 user/project 之上（Sec 14.3）。但论文没有显式给出 "通用放哪、项目专属放哪" 的决策准则。

---

## L1 论文明确承认的局限 / 未来工作
- Sec 15.6 **Threats to Validity** 明确承认：
  1. "The analysis rests on source-code reading, not runtime measurement. We do not claim to know how fast any of these systems are; we claim to know how they are structured." （Sec 15.6）
  2. "The qualitative scoring underlying the architectural comparisons involves judgment calls." （Sec 15.6）
  3. "The Claude Code analysis is the weakest link on reproducibility. It draws on a publicly circulated source snapshot from March 2026 rather than an official release" （Sec 15.6）
  4. framework-absence finding "is strong but structurally conservative ... we did not trace internal forks, plugins loaded via dynamic importlib/require, or transpiled distributions" （Sec 15.6）
  5. "We also compared each system independently rather than running all eleven on a shared task set. A head-to-head execution study would turn some of the qualitative scoring into measurable quantities." （Sec 15.6）
- Sec 15.5 承认 scaffold–capability frontier 只是 guiding intuition："We label this picture the scaffold–capability frontier and treat it as a hypothesis to be tested, not as a proven property"；"We do not produce such a measurement here." （Sec 15.5）
- Sec 17.2 **Future Work** 列出：统一评估框架、参考架构形式化规范、安全策略形式化验证、model–agent 共进化实证、跨系统 benchmark suite、协议采纳研究、纵向延续、meta-harness 经济学、因果分析（访谈）（Sec 17.2）。

## L2 从本研究视角看该论文未解决的问题（分析性判断，非原文）
- 未给出 capability placement 的**统一决策框架/矩阵**：Rec 14 只点了 Skills vs MCP，七条子系统只描述现状，没有回答 "给定一项能力 X，应放 Harness 还是 Skill 还是 Config" 的系统化判据。
- 未研究 **Skill↔Harness 能力迁移的触发条件与代价**：描述了 policy 迁移现象，但未分析什么情况下该迁、迁移的风险（如 prompt 变薄导致模型行为漂移）。
- 未触及 **project-specific 能力与通用能力的边界判定**（GitSkills 场景正是项目专属 skill 与通用 harness 能力的重叠地带）。
- 描述性为主，缺乏对 placement 选择的**因果/性能验证**（作者自承未做 head-to-head）。

## O1 与本研究（GitSkills 上挖掘 Skill–Harness 职责边界与重叠）的重叠
- 直接重叠：Sec 12.5 对 skills 的定义、加载/激活/门控机制、Table 10 的多系统 skill 实现对比；Sec 16.8 Rec 14 的 Skills-vs-MCP placement；Sec 14.5 政策从 prompt 到 config 的迁移。
- 本研究可借力：把论文的 "七子系统 harness anatomy" 作为 Harness 侧能力清单的参照系；把 "policy migrated out of prose" 作为能力迁移的已有证据；把 Rec 14 作为 placement 的已有先验。

## O2 最值得 Related Work 引用的原文引语（1-2 条 + 精确位置）
1. **（最核心，capability placement 的显式陈述）** Sec 16.8 Recommendation 14：
   > "Use Skills for capability templates (workflows, domain knowledge, procedural recipes) and MCP for external integrations (Slack, databases, internal APIs)—in that order of priority." ——`(Sec 16.8, Recommendation 14)`
2. **（能力迁移的关键证据）** Sec 14.5：
   > "As models internalize norms and harnesses grow governance surfaces, behavioral policy is moving from the prompt (where the model reads it) to configuration (where the platform enforces it)." ——`(Sec 14.5, "Policy migrated out of prose", Observation 3)`
3. （备选，harness 定义）Sec 2.1：
   > "An agent is a model plus a harness. The harness is everything except the model: the runtime that couples an LLM to the world—its loop, its tools, its context, its safety controls, its orchestration, and its extension surfaces." ——`(Sec 2.1)`

---

## 整体定位（3-5 句）
本论文属于 **harness 工程实证解剖派**：以 11 个生产系统源码为基础，定义 harness = 七张子系统，并记录 2026 上半年的 platform 转向。对 capability placement 问题，它**有显式但分散的贡献**：Sec 16.8 Rec 14 给出 Skills-vs-MCP 的 placement 准则，Sec 14.5 记录了 policy 从 prompt 到 config 的能力迁移，Sec 15.5 提出 scaffold-vs-model 的 frontier 直觉；但它没有提供系统化的 placement 决策矩阵，也没有分析项目专属 vs 通用能力的边界——这正是本研究（GitSkills）可以推进的空白。

---
---

# 论文二：Harnessing Agent Skills

## M1 元信息
- **标题**：Harnessing Agent Skills: Architectural Patterns and a Reference Architecture for Skill-Mediated LLM Agents
- **作者**：Boming Xia、Liming Zhu、Zhenchang Xing、Qinghua Lu、Dino Sejdinovic、Xiwei Xu（Responsible AI Research (RAIR) Centre / Adelaide University / CSIRO / UNSW）
- **年份 / venue**：v2，02 Nov 2026；arXiv 预印本 `arXiv:2606.20631v2 [cs.AI]`。页眉标注 "Xia et al.: Preprint submitted to Elsevier"，即投稿 Elsevier 的在审预印本。
- **链接**：HTML 全文 `https://arxiv.org/html/2606.20631v2`；摘要 `https://arxiv.org/abs/2606.20631`。

## M2 论文类型
架构论文（multivocal literature review + 参考架构构建与评估）：覆盖 36 个 practitioner 系统 + 51 篇学术论文，提炼 10 个 architectural patterns，构建四层参考架构（RA），并通过 8 个系统映射 + Deep Agents / Hermes 两个聚焦应用做评估。

## C1 研究问题
- 摘要："We identify architectural patterns for agent skill harnessing and organise their responsibilities into a reference architecture that makes these connections explicit."
- 中心问题（Sec 1）："how a reusable skill artefact participates in a particular agent run"——即从 skill artefact 到 skill-in-use 的过渡中，关于 availability / selection / use / evolution 的决策如何跨组件交互，影响 runtime control、trust boundaries、traceability（Sec 1）。
- RA 要回答的具体问题（Sec 5.1）："which functions address the concerns in Section 2.3, how their decisions and outputs depend on one another, and where implementations may vary."

## C2 核心方法 / 技术路线
- Multivocal literature review（Sec 3.1）：来源识别 → eligibility 评估 → practice 提取 → pattern synthesis/consolidation；2026 年 5 月检索。
- 参考架构构建（Sec 3.2）：改编 Galster & Avgeriou 的六步经验性 RA 方法；以 pattern catalogue 为中介，按 "所治理的对象" 把 responsibility 分组为层。
- 评估（Sec 6）：8 个系统的 documentary mapping（R/N/P 评级）+ Deep Agents 与 Hermes 的 focused technical applications（固定输入、钉住实现的 replay）。

## C3 主要发现 / 结论
- 10 个 patterns：5 个 core（Progressive Skill Activation、Skill–Execution Authority Separation、Verifiable Skill Contract、Runtime Skill-BOM、Skill–Agent Co-Evolution Loop）+ 5 个 supporting（Sec 4，Table 2）。
- RA 四层 + 两 substrate（Sec 5，Fig 8，Table 3）：**Supply Chain / Mediation / Execution Control / Evidence & Feedback** + Policy/Configuration 与 Identifier 两个 cross-cutting substrate。
- 映射发现（Sec 6.4）："Evidence & Feedback holds 14 of the 15 P and N ratings ... run-local repair was not established in any mapping"——前三层被广泛实现，证据/验证/反馈层是短板。
- "A skill's permission effects depend on host semantics and configuration"（Sec 6.4）：同一 allowed-tools 字段在 Claude Code/Copilot 预批准工具，但在 Deep Agents 配置下不改变执行。
- 应用发现：Deep Agents 的 file rule 留了 shell 路线；Hermes 的 full-rewrite preview 与实际 applied revision 不匹配（Sec 6.4 / 9）。

---

## D1 该论文如何定义 **Skill**？把哪些职责归给 Skill？
- 核心定义（Sec 2.1）：
  > "A skill artefact is an identifiable, persistent unit of behavioural guidance or intervention logic stored outside model weights, together with any associated metadata and resources. The host supplies or applies it as an individual, reusable unit through selection, invocation, an activation condition, or configuration. Its representation can be textual, executable, or both." （Sec 2.1）
- 摘要定义："Agent skills package reusable behavioural guidance and resources that large language model agents load or apply during a run."
- Sec 1 更宽："reusable units of behavioural guidance or intervention logic stored outside model weights ... They include instruction-based packages and programmatic forms that intervene in the agent loop." （Sec 1）
- 区分三个对象（Sec 2.1，Fig 1）：**skill artefact**（静态持久单元）→ **skill-in-use**（某次 run 中的参与，由 active skill context 表示）→ **skill-mediated behaviour**（可观测动作/输出）。
- 归给 Skill 的职责：封装可复用行为指导或干预逻辑、声明 capability needs / pre-approval（allowed-tools）、携带 verification criteria/contract（Verifiable Skill Contract）、携带资源（scripts/reference files）、承载版本与 provenance 标识。**关键：skill 只声明，不授权**——见 D2/P3。

## D2 该论文如何定义 **Harness**（及 skill harnessing 子层）？把哪些职责归给 Harness？
- 论文把 **skill harnessing** 定义为更大 harness 内的一个子领域：
  > "We use agent skill harnessing for the architectural responsibilities and mechanisms that govern skill supply, runtime participation, and executable effects, and link them to evidence and revision. It sits within the broader harness that coordinates context, tools, execution, and observation." （Sec 1）
- 摘要同义："Within the agent harness, agent skill harnessing comprises connected architectural responsibilities that govern which skills enter a run, which actions they can cause, and how their use is recorded and informs revision." （Abstract）
- 引用 harness 定义（Sec 8.1）："Agent harness research examines how context, tools, execution, and observation support model-driven action." 并引用外部化综述把 skills 通过 "selection, permission-checked binding, approval gates, audit records, and lifecycle feedback" 连到 harness（Sec 8.2）。
- 归给 Harness（在本 RA 中具体化为四层 responsibility blocks，Sec 5.3 / Table 3）：
  - **Supply Chain**：Distribution（安装/更新/接受持久修订）、Representation & Storage（保留 artefact 与资源）。
  - **Mediation**：Resolution & Admission（解析 scope、决定 selectable pool）、Activation & Context Realisation（建立 participation、提供 active skill context）。
  - **Execution Control**：Capability Authorisation（从 host/resource policy 决定动作权限，skill declarations 只是输入）、Runtime Action Control（强制执行：审批/沙箱/side-effect 控制）。
  - **Evidence & Feedback**：Run Evidence Capture（Skill-BOM）、Use Verification（可选）、Repair & Evolution（可选）。
  - 两个 substrate：Policy/Configuration（跨层规则）、Identifier（跨层标识链接）。
- 强调 **Execution Control 是 harness 职责，skill 不直接授权**："Skill–Execution Authority Separation governs how skill declarations enter the determination"（Sec 5.3 Layer 3）；"Concrete components can combine responsibilities or delegate them to shared harness services." （Sec 5.1）——即 skill 相关职责可由共享 harness 服务实现。

## D3 Skill 与 Harness 之间的交互方式
- **分阶段激活**（Progressive Skill Activation，Sec 4.1）：artefact available → selectable（暴露 compact descriptor）→ active（invocation/preloading/activation condition 提供 guidance 或施加 intervention）→ resource materialisation（独立决定提供哪些资源）。"descriptor-first disclosure keeps candidate skills discoverable while delaying full instruction loading." （Sec 4.1）
- **声明→授权**（Sec 4.2）："Mediation sends recognised skill declarations to Capability Authorisation, materialisation commands to Runtime Action Control before the content reaches the model, and participation events to Run Evidence Capture." （Sec 5.3 Layer 2）——skill 声明被送到 harness 的授权决策点。
- **执行门控**："Runtime Action Control enforces the decision alongside approval requirements, sandbox constraints, and side-effect controls. It gates operations proposed by the runtime or initiated during resource materialisation." （Sec 5.3 Layer 3）
- **证据/反馈回环**：run evidence → Run Evidence Capture（Skill-BOM）→ Use Verification → Repair & Evolution（run-local repair 回 Mediation；candidate revision 回 Distribution 接受）（Sec 5.3 Layer 4，Fig 8）。
- **范围级联**（Skill Scope Cascade，Sec 4.6）：organisation/user/project/file-path/agent 多 scope 的 visibility 与 precedence 解析。

## D4 执行主体：每类能力由谁执行？
论文显式区分（这是其核心贡献之一）：
- **模型（LLM）**：解释 skill guidance、产生 proposed action——但 "Fixed action proposals, candidate revisions, and approval decisions attribute each application outcome to host enforcement or acceptance, independently of model behaviour." （Sec 7.2 Internal Validity）——即评估时把模型行为与 host 执行解耦。
- **确定性代码（host/harness）**：Capability Authorisation（决定权限）、Runtime Action Control（执行门控）、Use Verification（独立 verifier）、Run Evidence Capture——全是 harness 的确定性职责。
- **独立 verifier（非模型自报告路径）**：Verifiable Skill Contract "introduce a verifier as a separate checking role ... The verifier evaluates the corresponding evidence outside the skill's self-report path" （Sec 4.3）。
- **外部执行环境**："Permitted operations reach the execution environment, whose observations return to the runtime" （Sec 5.3 Layer 3）——Execution Environment 是 interfacing system（tools/actions/workspace）。
- 关键划分原则：**skill 声明是输入，host policy 是决定者，host 执行控制是强制者**——三者分离（Sec 4.2 Solution）。

---

## R1 运行时控制机制（Skill 侧 vs Harness 侧）
| 机制 | 落侧 | 等级 | 证据 |
|---|---|---|---|
| Tool Dispatch / 工具调用编排 | Harness（Execution Control: Capability Authorisation + Runtime Action Control） | ①④ | Sec 5.3 Layer 3；Runtime Action Control "gates operations proposed by the runtime" |
| State / Checkpoint | 未单独列为责任块；session/run state 属 Agent Runtime（interfacing system） | ① | Sec 5.1 "The agent runtime ... are interfacing systems" |
| Recovery / 重试与错误恢复 | Harness（可选 Repair & Evolution: Runtime Skill Repair） | ① | Sec 4.6 "Runtime Skill Repair"；Sec 6.4 "run-local repair was not established in any mapping" |
| Permission / Sandbox | Harness（Execution Control），skill 声明仅为输入 | ①④ | Sec 4.2；Sec 5.3 Layer 3；Sec 6.4 shell 路线案例——④ 要求每条可执行路线都被覆盖 |
| Trace / Observability | Harness（Evidence & Feedback: Run Evidence Capture / Skill-BOM） | ① | Sec 4.4；Sec 5.3 Layer 4 |
| Context / Memory | Harness（Mediation: Activation & Context Realisation 提供 active skill context） | ① | Sec 5.3 Layer 2 |
| Completion Verification | Harness（可选 Use Verification，独立 verifier） | ①④ | Sec 4.3 "outside the agent's output path"；④ 验证不变量 |
| Skill 激活/选择 | Skill 声明（descriptor/triggers）+ Harness 执行（Mediation） | ① | Sec 4.1 |

> 注：本论文是架构规范（RA），R1 多为 ①（规定责任归属），部分 ④（要求运行时不变量，如 "每条到受保护资源的路线都要被覆盖"，Sec 6.4）。它没有提供实现代码（非本论文目的）。

---

## P1 是否显式讨论 "某项能力应该放在哪里"（Harness-native / Skill-native / Tool / Project Config）？
**是，这是本论文的核心贡献——整个 RA 就是一个 capability placement 的责任分配框架。** 证据：
- 四层 RA 明确把 skill-harnessing 责任分到 **Supply Chain / Mediation / Execution Control / Evidence & Feedback**，并声明边界："Their boundaries separate artefact identity from participation, participation from action permissions, and evidence capture from judgements based on it." （Sec 5.1）
- 显式区分 **skill-specific decisions 与 shared harness mechanisms**："The RA organises their responsibilities into four layers ... separating permission determination from enforcement and routing persistent revisions through acceptance ... distinguishing skill-specific decisions from shared harness mechanisms." （Abstract；Sec 5.1 "Concrete components can combine responsibilities or delegate them to shared harness services"）
- 最关键的 placement 判定——**Skill–Execution Authority Separation**（Sec 4.2 / Table 2）：
  > "Separate skill-exposed behavioural guidance from the policy decision governing capability use. A skill artefact may describe requirements or carry pre-approval declarations, which the host interprets ... At action time, the host determines the applicable permissions, including the scope and lifetime of any skill-derived grant." （Sec 4.2 Solution）
  即：**行为指导/能力声明 → Skill 侧；权限决定与执行强制 → Harness（Execution Control）侧**。
- Policy/Configuration 作为 cross-cutting substrate："The Policy/Configuration Substrate supplies the rules consulted for admission, acceptance, activation, authorisation, execution, verification, repair, and evidence retention." （Sec 5.4）——把配置规则独立为跨层 substrate。
- Tool / Execution Environment 被定位为 interfacing system（Sec 5.1），不在四层内但受 Runtime Action Control 门控。
- 局限：placement 维度是 **按 RA 四层** 而非按 {Harness/Skill/Tool/Config} 四象限组织；它回答 "skill-harnessing 责任该放哪层"，但没有横向比较一个能力该做成 harness 原生 vs skill vs tool vs config 的决策准则（不过 Sec 4.2 已隐含：授权绝不能放 skill）。

## P2 是否讨论 Skill 与 Harness 之间的能力迁移 / 职责重分配？
**部分讨论，角度与论文一不同。**
- **Skill 侧的能力演化（feedback → artefact revision）**：Skill–Agent Co-Evolution Loop（Sec 4.5）——run evidence 产生 candidate skill changes，经 validation 后进入共享 skill supply；"accepted skills shape future runs, and run evidence informs changes"。这是 **运行时经验 → skill 包** 的迁移（与论文一 Hermes agent-authored skills 呼应）。
- **责任可在 skill 与共享 harness 服务间重分配**：Sec 5.1 "Concrete components can combine responsibilities or delegate them to shared harness services"；Sec 8.2 对比相关工作时指出 SkillGuard "treats skills as permission-bearing artefacts" 而本 RA 把它拆成 Capability Authorisation + Runtime Action Control 两个责任——即同一能力（权限）可以放在 skill 侧（permission-bearing artefact）或拆到 harness 侧，RA 选择后者。
- **但未显式讨论 "把 prompt 里的流程编译进 harness" 或 "把 harness 能力下沉到 skill" 这类双向迁移作为设计杠杆**；也未讨论能力迁移的触发条件。能力迁移主要体现为 run→skill 的反馈演化（4.5）和责任在组件间的委托（5.1），而非 skill↔harness 的类别迁移。记为 **部分讨论**。

## P3 三对边界的划分
- **确定性机制 vs 模型判断**：**明确且是核心划分**。Sec 4.2 把 host 的权限决定/执行强制（确定性）与模型对 guidance 的解释（随机）分离；Sec 4.3 要求 verifier "outside the skill's self-report path" / "outside the agent's output path"（独立于模型自报告）；Sec 7.2 "attribute each application outcome to host enforcement or acceptance, independently of model behaviour"——评估方法本身就把二者解耦。力（force）表述："treating prose references as permission grants confuses stated needs with authorised use" （Sec 4.2 Forces (i)）。
- **运行时职责 vs 任务流程**：RA 四层把运行时职责切片（Supply/Mediation/Execution/Evidence），但**没有把 "任务流程/workflow" 作为独立层**讨论；任务流程隐含在 skill guidance（"workflows" 可作为 skill 内容）与 agent runtime 中。论文未显式划分运行时职责 vs 任务流程的边界——**基本未讨论**（仅 Sec 1 提到 "Workflows, plans ... Can organise skill use within a larger execution process"，Table 1）。
- **通用能力 vs 项目专属能力**：通过 **scope** 处理。Skill Scope Cascade（Sec 4.6）："Skill artefacts may exist at multiple scopes, from system or organisation level to project, workspace, user, file-path, or agent level ... Visibility and precedence rules determine which skills are visible and resolve competing artefacts." 力："contextual locality versus governing authority: local skills may better fit the task, while higher-level scopes may encode shared policy"。Sec 6.4 强调权限效果依赖 host semantics + configuration。但没有上升为 "通用放哪、项目专属放哪" 的原则——**部分讨论（scope 机制层面）**。

---

## L1 论文明确承认的局限 / 未来工作
Sec 7 **Threats to Validity**：
- Construct（7.1）："Translating vendor-specific descriptions into the skill definitions and mapping rules involves judgement, particularly where shared harness mechanisms implement skill-related functions"；50/51 学术论文用 arXiv 版，43 篇来自 2026，影响机制可见度。
- Internal（7.2）：作者自研自评估 RA，8 个映射系统都来自 review 语料，"can favour interpretations consistent with the proposed structure"；但 mapping 记录了 15 个 partial/unestablished，Deep Agents 在语料外测试。
- External（7.3）：评级频率只描述 8 个 purposively selected 系统；学术检索限 2025+ 标题，早期工作或用 "instructions/rules" 描述的等价机制可能被低估；"Host policies, interfaces, and documentation evolve, so mechanism-level findings attach to the documented or tested versions and configurations."
- Reliability（7.4）：除 jointly assessed pilot 外由一作完成；但 "records linking source practices to patterns, responsibilities, and ratings make these interpretive decisions inspectable"；replay 可复现。
- 结论层局限（Sec 6.4 / 9）：Evidence & Feedback 层是短板（14/15 partial/unestablished），run-local repair 在任何映射中都未建立；"where these responsibilities are required, they need explicitly allocated mechanisms." （Sec 9）
- 未单列 Future Work 章节；但 Sec 6.4 与 9 暗示：证据/验证/反馈机制需要显式分配与配置、架构评审应沿每条到受保护资源的路线追踪。

## L2 从本研究视角看该论文未解决的问题（分析性判断，非原文）
- RA 把 skill-harnessing 责任分四层，但**没有给出跨层（Harness / Skill / Tool / Config）的 placement 决策表**——即给定一项能力，判断它该落在哪一层的可操作准则（Sec 4.2 只给了 "授权不放 skill" 这一条强约束）。
- 未研究 **能力在 skill 与 harness 间迁移的条件与代价**（P2 仅部分）。
- 映射是 documentary（文档级），"Mapping ratings describe documented realisation; the focused applications test operation"（Sec 7.1）——对真实运行时行为的覆盖有限（作者自承）。
- 未涉及 **项目专属 skill 与通用 harness 能力的重叠/冲突判定**（GitSkills 场景），尽管 Skill Scope Cascade 提供了 scope 机制。

## O1 与本研究的重叠
- 直接重叠：Sec 2 对 skill artefact / skill-in-use / skill-mediated behaviour 的三分定义；Sec 4.2 Skill–Execution Authority Separation（授权归 harness、声明归 skill）；Sec 5 的四层 RA 与 Policy/Configuration substrate；Sec 6.4 关于 "skill 权限效果依赖 host 配置" 的发现。
- 本研究可借力：把 RA 四层作为 skill-harnessing 责任的参照坐标系；把 Sec 4.2 的分离原则作为 "能力不该放哪" 的强先验；把 Sec 6.4 的路线追踪方法用于审查 GitSkills 中能力是否被正确门控。

## O2 最值得 Related Work 引用的原文引语（1-2 条 + 精确位置）
1. **（最核心，capability placement 的责任分离原则）** Sec 5.1（或 Abstract）：
   > "The reference architecture organises their responsibilities into four layers (Supply Chain, Mediation, Execution Control, Evidence & Feedback) and two cross-cutting substrates, separating permission determination from enforcement and routing persistent revisions through acceptance." ——`(Abstract)`；同义见 `(Sec 5.1)`: "Their boundaries separate artefact identity from participation, participation from action permissions, and evidence capture from judgements based on it."
2. **（Skill vs Harness 授权边界的强陈述）** Sec 4.2：
   > "Separate skill-exposed behavioural guidance from the policy decision governing capability use. ... At action time, the host determines the applicable permissions, including the scope and lifetime of any skill-derived grant." ——`(Sec 4.2, "Skill–Execution Authority Separation")`
3. （备选，"能力放哪"的概括）Abstract：
   > "distinguishing skill-specific decisions from shared harness mechanisms." ——`(Abstract)`

---

## 整体定位（3-5 句）
本论文属于 **skill-harnessing 架构规范派**：通过 multivocal review 提炼 10 个 pattern，构建四层参考架构，把 skill 相关责任显式分配到 Supply/Mediation/Execution Control/Evidence & Feedback，并以 Policy/Configuration 与 Identifier 为跨层 substrate。对 capability placement 问题，它的贡献是**最系统化的**：Sec 4.2 明确把 "行为指导/能力声明" 划到 Skill、把 "权限决定与执行强制" 划到 Harness，RA 整体就是一个责任分配框架；但它没有提供跨 Harness/Skill/Tool/Config 的通用 placement 决策准则，也未分析能力迁移的触发条件——这是与论文一互补、且本研究可继续推进的空白。
