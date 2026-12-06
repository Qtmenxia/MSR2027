# 论文精读提取：SIGIL 与 Formal Skill

> 研究主题：Agent 能力应该放在 Skill 还是 Harness 中（Skill–Harness 职责边界 / Capability Placement）。
> 本文件按 `lit_review_rubric.md` 的 M1–O2 编号逐项提取，所有引语保留英文原文并标注位置。
> 证据来源：arXiv HTML 全文（`https://arxiv.org/html/2607.27309v3`、`https://arxiv.org/html/2605.19604`），已下载为本地 `sigil.html` / `formalskill.html` 并转纯文本精读。

---

## 论文一：SIGIL: Skill Compilation for Reliable and Efficient Agent Execution

### 元信息
- **M1**：标题 *SIGIL: Skill Compilation for Reliable and Efficient Agent Execution*；作者 Jayanaka Dantanarayana, Savini Kashmira, Lingjia Tang, Jason Mars；单位 University of Michigan, Ann Arbor, USA；arXiv:2607.27309v3 [cs.SE]，29 Sep 2026；HTML 全文 `https://arxiv.org/html/2607.27309v3`，摘要 `https://arxiv.org/abs/2607.27309`。
- **M2**：架构/系统论文（编译器 + 运行时 harness），附带基准评测。提出 Skill Compilation 方法与 SIGIL 编译器，定义 AIS/AG-IR，并在 11 个 compliance-critical skills + SkillsBench 上评测。

### 核心内容
- **C1（研究问题）**：技能以自然语言给出，运行时模型必须自己解释步骤、排序、停止条件并协调执行，导致遵循度不稳定且 token 成本高。
  > "Providing a skill to an agent does not ensure that the agent will follow its instructions exactly as specified. The runtime model must interpret the prescribed steps, their ordering, and stopping conditions while coordinating execution and making the semantic decisions required by the task." (Sec 1)
  > "The model may skip required steps, perform them in the wrong order, or continue past a specified stopping point, failing to adhere to the skill's procedure." (Sec 1)
- **C2（核心方法）**：Skill Compilation——编译期模型从 skill 文本抽取 source-grounded requirements，用 Agent Instruction Set (AIS) 表示并组织成 Agent Intermediate Representation (AG-IR，typed control/data-flow graph)，经 validation-and-repair 后，用固定规则**确定性地 lowering** 成可执行的 Jac harness，全程不再 reinterpret skill。保留留给模型的决策。
  > "SIGIL, a compiler that translates natural-language skills into executable agent harnesses. A compile-time agent explicitly extracts source-grounded requirements from the skill ... It then deterministically generates an executable harness without reinterpreting the skill." (Sec 1)
- **C3（主要发现）**：在 11 个 compliance-critical skills 上，Opus 编译的 harness 跨 4 个运行时模型达到 100% mean Skill Adherence，而直接执行 SKILL.md 仅 26.2–54.0%；3/4 模型总 token 降 21–45%；SkillsBench Task Macro Pass Rate 绝对提升 3.5–35.7 pp。
  > "With Opus-compiled harnesses, all four runtime models achieve 100% measured mean SA ... compared with 26.16% to 53.95%" (Sec 4.1.1)
  > "Total runtime tokens decrease by 21–45% for three models" (Abstract / Sec 4.2)

### 职责定义与边界（本研究最关心）
- **D1（如何定义 Skill，把哪些职责归给 Skill）**：Skill 是自然语言写成的、可复用的过程规范模块，是需求的**源（source specification）**。
  > "Agent skills package procedural instructions, scripts, and supporting resources into reusable modules. Formats such as SKILL.md can specify which tools to use, which steps to follow, how actions should be ordered, how exceptions should be handled, and what actions must not occur" (Sec 1)
  > "A natural-language skill specifies operations and relationships among them." (Sec 2)
  > 编译时 skill 文本及其资源是 "the source artifact"："retains links from represented requirements to their source text"、"Retain links from represented requirements to their source text." (Sec 2.3 Source fidelity)
  > 即：Skill 侧职责 = 用自然语言规定 operations、ordering、dependencies、branches、loops、parallel execution、prohibited paths、conditions/exceptions，以及工具绑定与领域知识（Sec 2.2 "procedural structure"）。
- **D2（如何定义 Harness / runtime，把哪些职责归给 Harness）**：Harness 是编译产出的**可执行 agent 程序**（用 Jac 语言），负责强制过程结构并协调执行。
  > "Our key insight is that an agent harness can enforce the skill's required steps and ordering, while the model handles the semantic decisions required by the task." (Sec 1)
  > "A reusable harness can take on this coordination, leaving semantic decisions and open subprocedures to the runtime model." (Sec 1)
  > "Validated AG-IR is lowered to Jac using fixed rules ... At runtime, the harness passes state between operations, invokes bound implementations, and supplies model calls with their declared inputs and scoped knowledge." (Sec 3.4)
  > 即：Harness 侧职责 = 过程协调（排序/依赖/分支/条件/禁止路径的强制）、状态在操作间传递、调用绑定的可执行实现、为模型调用提供 scoped 输入与知识。
- **D3（Skill↔Harness 交互机制）**：编译流水线 + 运行时派发。
  - 编译期四阶段：source interpretation & resource preparation → requirement-to-AG-IR construction → validation & repair → deterministic lowering (Sec 3.3, Figure 3)。
  - 编译产物通过 MCP 提供给外层 agent 选择与协调：
    > "Skills aggregated before compilation can produce one artifact; separately compiled artifacts are selected and coordinated by an outer runtime agent." (Sec 3.4)
    > "SIGIL provided compiled harnesses through MCP." (Sec 4.3)
  - Lowering 是确定性的，不再调用模型或重解 skill：
    > "Validated AG-IR is lowered to Jac using fixed rules, without model calls or source reinterpretation" (Sec 3.4)
- **D4（执行主体划分——模型判断 vs 确定性代码 vs 外部 Tool）**：论文**显式区分**为三类执行类型，这是全文的核心划分判据：
  > "These instructions, together with the available resources, determine which of the following three execution types applies." (Sec 2.2)
  1. **Executable operations** → 确定性代码/工具：
     > "When the skill or its resources provide a function, script, database query, or tool for an operation, the harness calls that implementation." (Sec 2.2)
  2. **Semantic computations** → 模型判断：
     > "When an operation requires interpretation and no task-specific implementation is provided, the harness asks the model to produce its result ... The harness determines the operation's inputs and its place in the procedure, while the result depends on model judgment." (Sec 2.2)
  3. **Delegated execution** → 运行时 agent（子过程内部编排开放）：
     > "The harness assigns a subprocedure to a runtime agent when its internal steps are left open." (Sec 2.2)
  AIS 指令集（Table 1）据此分为 Semantic（SELECT/EXTRACT/MUTATE/GENERATE，结果留给模型）、Delegated（DELEGATE）、Executable（COMPUTE/OBSERVE/ACT）、Control（BRANCH/LOOP/PARALLEL/CALL）、Termination（RETURN）。

### 运行时控制机制（R1）
| 机制 | 落在哪侧 | 等级（①仅提及 ②要求 Agent 执行 ③提供脚本/代码实现 ④要求运行时保证不变量） | 原文证据 |
|---|---|---|---|
| Tool Dispatch / 工具调用编排 | Harness（编译产物确定性调用绑定实现；外层 runtime agent 选择/协调 artifact） | ③ 提供代码实现（Jac lowering：ACT→bound external ops，COMPUTE→local logic） | "COMPUTE lowers to local program logic, while OBSERVE and ACT lower to their bound external operations." (Sec 3.4) |
| State / Checkpoint | Harness | ③ 提供实现（carries → typed runtime state，在操作间传递） | "carries become typed runtime state. At runtime, the harness passes state between operations" (Sec 3.4) |
| Recovery / 重试与错误恢复 | 编译期有 validation-and-repair；运行时恢复未显式机制化 | ③ 编译期 repair loop 提供实现；运行时 ① 仅提及（delegated 子过程自行处理） | "Compilation fails if errors remain after the repair budget is exhausted." (Sec 3.3)；运行时无通用恢复循环 |
| Permission / Sandbox（权限与沙箱） | Harness（通过程序结构排除禁止路径、条件门控） | ④ 要求运行时保证不变量（结构性强制） | "prohibited behavior must be excluded ... 'never place PHI in logs' can be represented by excluding represented paths that supply identified PHI-carrying values to a logging ACT." (Sec 3.2)；"A harness can make the check part of the execution path and block transmission unless the applicable condition is satisfied" (Sec 2.1) |
| Trace / Observability | 评测侧（运行时 trace 供 judge 评分） | ② 要求执行时留 trace，① harness 本身不内置可观测抽象 | "GPT-5 judges every requirement against the reference DAG using the task, available executable structure, and execution trace." (Sec 4.1.1) |
| Context / Memory | Harness（instruction-scoped knowledge K） | ③ 提供实现（按步骤 scoped 注入模型调用） | "SIGIL's compiled harness supplies each call with inputs and knowledge blocks relevant to its step" (Sec 4.2)；"KK holds instruction-scoped knowledge" (Sec 3.2) |
| Completion Verification（完成验证/不变量保证） | Harness（结构编码保证所需操作必执行、禁止路径不可达） | ④ 要求运行时保证不变量；但语义结果正确性不由 harness 保证 | "Applicable required operations must execute on the relevant paths, while prohibited behavior must be excluded." (Sec 2.3)；"Structural encoding either enforces the requirement through deterministic logic or requires a model call to perform the prescribed step." (Sec 4.1.3)；"Binding resolution and structural validity also do not guarantee that an external operation succeeds or that a runtime model returns a correct semantic result." (Appendix A.2) |

### Capability Placement（重点核查）
- **P1（是否显式讨论"能力该放哪"）**：**是**，且是论文核心论点。
  > "Our key insight is that an agent harness can enforce the skill's required steps and ordering, while the model handles the semantic decisions required by the task." (Sec 1)
  > Figure 1(a): "SIGIL compiles natural-language skills into executable agent programs, encoding prescribed procedure in program structure while retaining semantic model operations." (Figure 1)
  > 归属判据：属于 *procedural structure*（ordering, dependencies, branches, loops, parallel execution, prohibited paths）的 → 进 harness 程序结构；属于 *semantic decisions* 或内部编排开放的 *open subprocedures* 的 → 留给运行时模型/agent。
- **P2（是否讨论 Skill↔Harness 能力迁移/职责重分配）**：**是**，论文本质就是一次 Skill→Harness 的能力迁移。
  > Abstract: "We introduce Skill Compilation, which translates the procedure prescribed by an authored skill into an executable harness while preserving decisions left to the model." (Abstract)
  > 迁移内容：把原本每次运行都要由模型解释的"过程协调职责"（步骤、排序、停止条件、禁止行为）从 Skill 文本搬进 harness 代码；保留模型的语义判断与开放子过程。对比 GEPA/SkVM 只优化指令文本、运行时 guard 只拦截违规动作：
  > "better instructions alone do not ensure that the model follows the prescribed procedure ... checking proposed actions alone does not ensure that every required step is performed." (Sec 1)
- **P3（三对边界的划分）**：
  - **确定性机制 vs 模型判断**：**显式讨论**。用"结构编码占比"量化：
    > "Structural encoding either enforces the requirement through deterministic logic or requires a model call to perform the prescribed step. For required model calls, the harness enforces their occurrence under the applicable conditions, while their outputs remain model-dependent." (Sec 4.1.3)
    > Opus/GLM-5.3/GPT-5.6-Sol 结构编码占比分别为 83.7% / 81.1% / 72.3%，"instruction-only" 留给模型的要求占比越高，遵循度波动越大 (Sec 4.1.3, Figure 5)。
  - **运行时职责 vs 任务流程**：**显式讨论**。运行时职责 = 过程协调（harness），任务流程中的语义判断 = 模型：
    > "A reusable harness can take on this coordination, leaving semantic decisions and open subprocedures to the runtime model." (Sec 1)
    > 但注意：harness 强制的是"流程结构"，不保证"语义正确"——"This enforces the required check and ordering, but does not guarantee correct PHI identification." (Sec 2.1)
  - **通用能力 vs 项目专属能力**：**未讨论**。论文未在此轴上做归属选择；评测的是领域特定的合规技能，编译机制本身通用，但未对"通用 vs 项目专属"做划分论证。

### 局限与未解决问题
- **L1（论文明确承认的局限）**：
  1. 验证器只能保证"未发现未解决问题"，不能机械证明源解释完整或语义实现正确：
     > "Passing these checks means that no unresolved issue was identified by the validator. It does not mechanically prove complete source interpretation or correct semantic realization. In particular, the compiler's recovered requirements and the independently reviewed evaluation requirements need not coincide." (Appendix A.2)
  2. 结构有效性不保证外部操作成功或模型语义结果正确：
     > "Binding resolution and structural validity also do not guarantee that an external operation succeeds or that a runtime model returns a correct semantic result." (Appendix A.2)
  3. 语义正确性明确不在范围内："This enforces the required check and ordering, but does not guarantee correct PHI identification." (Sec 2.1)
  4. 遵循度残差来源："the adherence gaps ... arise when compilation omits requirements or the runtime model fails to follow requirements retained only as instructions." (Sec 4.1.3)
  5. 评测局限：mandate realization 分析 "does not estimate variation across repeated compilations." (Appendix E.3)
  6. （无专门的 Limitations 章节，局限分散于附录与正文。）
- **L2（本研究视角下未解决的问题，分析性判断）**：
  - 未给出"某项能力**事前**应放 Skill 还是 Harness"的判据框架，判据是编译期由模型从 skill 文本中事后抽取的。
  - 未讨论通用能力 vs 项目专属能力的归属（P3 第三轴缺失）。
  - 运行时无通用恢复/重试/容错机制（R1 Recovery 仅编译期 repair）；无 checkpoint/rollback 的运行时抽象。
  - 编译成本未计入（"excluding compilation cost"，Sec 4.2），且依赖单一强编译期模型；编译产物在 skill 修订后的增量更新未讨论（仅 Sec 1 提及手写 harness 难保持一致，但未给出 SIGIL 的增量方案）。
  - Permission/Sandbox 仅靠"排除程序路径"结构强制，不提供运行时沙箱/权限系统。

### 与本研究的关系
- **O1（重叠部分）**：SIGIL 是"把 Skill 里的过程**编译进** Harness 运行时"最直接的案例，完全命中本研究命门。它用 AIS 三类执行类型 + "结构编码 vs instruction-only" 量化，给出了一套把职责从 Skill 侧迁移到 Harness 侧的**可操作判据**（procedural structure → harness 确定性代码；semantic decision / open subprocedure → 模型）。其 source fidelity / structural realization / execution preservation 三要求，本质是对"迁移后行为不变量"的规定。
- **O2（最值得 Related Work 引用的 1–2 条原文引语）**：
  1. 能力归属总纲（Sec 1）：
     > "Our key insight is that an agent harness can enforce the skill's required steps and ordering, while the model handles the semantic decisions required by the task." —— 可直接作为"Skill↔Harness 划分判据"的代表引语。
  2. 迁移主张（Abstract）：
     > "Skill Compilation, which translates the procedure prescribed by an authored skill into an executable harness while preserving decisions left to the model." —— 用于 Related Work 定位"编译派"。
  3. （备选）确定性 vs 模型判断的量化判据（Sec 4.1.3）：
     > "Structural encoding either enforces the requirement through deterministic logic or requires a model call to perform the prescribed step."

### 整体定位（3–5 句）
SIGIL 属于"把 Skill 编译进 Harness"的编译派，是本研究主题最直接的对应工作。它提出的核心判据是：procedural structure（排序/依赖/分支/禁止路径）归 Harness 的确定性程序结构，semantic decisions 与 open subprocedures 留给模型——并以"结构编码占比"将这条边界量化。它证明了 Skill→Harness 的能力迁移能同时提升遵循度（至 100%）与 token 效率，但语义正确性、运行时恢复与"事前归属判据"仍在范围之外。对我们的价值是提供了一套把能力迁移**形式化**（AIS/AG-IR）并**度量**（mandate realization）的语言。

---

## 论文二：Formal Skill: Programmable Runtime Skills for Efficient and Accurate LLM Agents

### 元信息
- **M1**：标题 *Formal Skill: Programmable Runtime Skills for Efficient and Accurate LLM Agents*；作者 Xi Zhang, Meijun Gao, Yuntian Zhao, Xinyu Tan, Yilun Yao, Feiyu Wang, Yanshu Wang, Dingsiyi Tong Yang；arXiv:2605.19604v1 [cs.AI]，19 May 2026；HTML 全文 `https://arxiv.org/html/2605.19604`，摘要 `https://arxiv.org/abs/2605.19604`；实现 `https://github.com/PKULab1806/FairyClaw`。
- **M2**：架构/系统论文（运行时抽象 + 实现 FairyClaw）+ 基准评测（Harness-Bench，75 tasks，6 个 harness 对比）。

### 核心内容
- **C1（研究问题）**：现有 skill 大多是非正式的——过程是模型读的长自然语言文档；schema 级工具接口只结构化单个动作，不定义拥有 phase order、recovery、completion 的 skill 级工作流。
  > "the procedure itself is primarily a document read by the model" (Sec 1)
  > "schema-level tool interfaces ... make tool invocation more structured, but usually do not define a skill-level workflow that owns phase order, recovery, and completion." (Sec 1)
  > "Informal Skills are costly ... ambiguous ... weak ... brittle because recovery state is usually implicit in the transcript rather than represented as skill-local runtime state." (Sec 1)
- **C2（核心方法）**：Formal Skill——把可复用能力从纯自然语言产物转成**结构化可执行对象**，含 5 组件：(1) JSON metadata + action schemas；(2) reliable Python executors（确定性验证、有界副作用）；(3) lifecycle hooks（中介模型/工具调用）；(4) skill-local runtime state（phase/evidence/gates/recovery context）；(5) routing metadata。在 FairyClaw（事件驱动运行时）中实现：single-step planner、typed history IR、capability registry、hook pipeline、persistent session state、sub-agent delegation、skill routing。
  > "A Formal Skill converts a reusable agent capability from a purely natural-language artifact into a structured executable object with five components" (Sec 1)
  > "the model reasons and chooses among structured actions, while the runtime owns the procedural invariants." (Sec 1)
- **C3（主要发现）**：Harness-Bench 上 6 个 harness 中平均综合分 0.690（按两模型家族均值排第 3，gpt-5.4 组第 1）；每任务 49.0K tokens，比其他 5 个均值低约 48%、比次高效者低约 33%；代表性 code-debugging 任务 FairyClaw 得分最高（gpt-5.4: 0.865，gemini: 0.843）。
  > "FairyClaw obtains an average overall score of 0.690, ranking third by mean score across two model families and first in the gpt-5.4 group, while using ... 49.0K tokens per task on average. This per-task token use is about 48% lower than the mean of the other five harnesses and about 33% lower than the next most token-efficient harness." (Sec 1)

### 职责定义与边界（本研究最关心）
- **D1（如何定义 Skill，把哪些职责归给 Skill）**：区分两种 skill。
  - 非正式 Skill（现状）：过程是文档。
    > "text-packaged procedural skills such as Claude-style skills and many SKILL.md libraries bundle discovery metadata, Markdown procedures, auxiliary files, and optional scripts; tools may be invoked inside the procedure, but the procedure itself is primarily a document read by the model." (Sec 1)
  - Formal Skill（目标）：可复用能力 = **runtime-native 可执行对象**，skill 自身拥有 5 组件（schemas / executors / hooks / skill-local state / routing metadata）。注意这是一种"skill 被提升为运行时一等对象"的重新定义——过程知识仍归属 skill，但从 prose 变成可执行对象：
    > "Formal Skill makes the reusable procedure itself a first-class runtime object with compact descriptions, executable policy, lifecycle control, and observable state." (Sec 2.3)
    > "the runtime owns the procedural invariants" 而 skill 贡献"executable policy"——边界在 Sec 3.3 三平面：action plane（模型可见动词，JSON 定义接口）、control plane（hooks，由 skill 提供、runtime 执行）、state plane（skill-local runtime state）。
- **D2（如何定义 Harness / runtime，把哪些职责归给 Harness）**：FairyClaw 运行时提供**通用运行时服务**，是执行 Formal Skill 的基底。
  > "FairyClaw is an event-driven LLM-agent runtime with a single-step planner, typed history Intermediate Representation (IR), capability registry, hook pipeline, persistent session state, sub-agent delegation, and Formal Skill routing." (Sec 1)
  > "Its role is not to add another long system prompt, but to provide the concrete runtime services that a Formal Skill requires: plugin loading, capability routing, hook execution, persistent session state, typed history, workspace scoping, and parent-child task collaboration." (Sec 3.4)
  > 即 Harness 侧职责 = 插件加载、能力路由、hook 执行、持久化会话状态、类型化历史、工作区作用域、父子任务协作——这些是**通用运行时机制**，不包含具体领域过程。
- **D3（Skill↔Harness 交互机制）**：
  - Skill 打包为 capability plugin：manifest 声明 tools 与 hooks；config 定义确定性策略参数；scripts 实现 executors 与 hook 逻辑 (Sec 3.3)。
  - 运行时在每次模型决策前解析 tools/hooks/config/state：
    > "A Formal Skill is ... registered as a capability plugin whose tools, hooks, configuration, and state are resolved by the runtime before each model decision." (Sec 3.4)
  - **Skill routing**：父 planner 为子任务创建子会话，只暴露路由到的 skill 工具与 hook 策略 (Algorithm 1, Sec 3.4)：
    > "FairyClaw separates always-available orchestration tools from domain-specific Formal Skills. The parent planner can create a sub-session with a narrower task, workspace, deliverable contract, and routed skill set; the sub-session then sees only the tools and hook policies required for that work." (Sec 3.4)
  - **Hook pipeline**：在 LLM 与 tool 边界的命名干预点运行（before_llm_call / after_llm_response / before_tool_call / after_tool_call），把 skill-local state 转成工具可见性、提示引导、策略检查、续跑决策 (Sec 3.3, Figure 1; Sec 3.5 Table 2)。
- **D4（执行主体划分）**：论文**显式区分**——模型做任务相关推理与动作选择；executors/hooks/state 是确定性代码。
  > "The model still reasons about the task and chooses actions, but the action surface is governed by code, schema, state, and hooks." (Sec 3.2)
  > "reliable executors that implement actions with deterministic validation and bounded side effects" (Abstract / Sec 1)
  > "each hook is a small deterministic boundary program around a single model or tool step." (Sec 3.5, Table 2 caption)
  > JSON 侧定义模型可见接口，Python 侧决定实际发生什么：
  > "The JSON side tells the model what operation exists and what arguments are valid; the Python side decides what actually happens, including path checks, command allowlists, patch-shape validation, and structured output." (Sec 3.3)

### 运行时控制机制（R1）
| 机制 | 落在哪侧 | 等级 | 原文证据 |
|---|---|---|---|
| Tool Dispatch / 工具调用编排 | Skill（hooks 按 phase 过滤可见工具）+ Runtime（routing 暴露工具集） | ③ 提供代码实现（hook 程序 + 路由算法） | "before_llm_call ... filters visible tools by r.phase" (Algorithm 2)；"Expose default orchestration tools plus routed skill tools" (Algorithm 1) |
| State / Checkpoint | Skill-local runtime state + Runtime 持久化 | ③ 提供实现 + ④ 运行时每步持久化 | "skill-local runtime state that records phase, evidence, gates, and recovery context" (Abstract)；"after one LLM decision and its tool effects, the runtime persists the turn, updates skill state" (Sec 3.4) |
| Recovery / 重试与错误恢复 | Skill hooks（失败回退 phase、阻止静默完成、安排续跑） | ③ 提供实现 + ④ 不变量（gate 未过则 session 保活） | "after_llm_response ... forces evidence collection in reproduce, forces verification in verify, or schedules a report-stage follow-up when gates remain unresolved. Prevents silent completion" (Table 2)；verify 失败 → 返回 patch："verify -> report on pass, verify -> patch on fail" (Table 2) |
| Permission / Sandbox（权限与沙箱） | Skill hooks（before_tool_call 检查路径/补丁形状/命令策略） | ③ 提供实现 + ④ 副作用前阻断 | "before_tool_call ... For patch calls, checks target existence, protected path patterns, and required hunk markers ... Blocks malformed calls before side effects. Protected edits are redirected to an artifact message" (Table 2) |
| Trace / Observability | Runtime（typed history IR）+ 评测 proxy | ③ 提供实现 | "typed history Intermediate Representation (IR)" (Sec 1)；评测侧 "a local usage proxy ... records every model request and response" (Sec 4.1) |
| Context / Memory | Skill（phase-local guidance 注入）+ Runtime（persistent session state） | ③ 提供实现 | "injects phase-local workflow guidance" (Algorithm 2)；"persistent session state" (Sec 1)；"the model receives fewer irrelevant tool descriptions, and the enabled skill can inject only phase-local guidance rather than a full procedural manual" (Sec 3.4) |
| Completion Verification（完成验证/不变量保证） | Skill gates + Runtime hooks（gate 未过阻止完成） | ④ 要求运行时保证不变量（由 hook 强制） | "prevent completion when verification or artifact gates remain open" (Sec 3.2)；"Completion is blocked until verification has passed and required artifacts inferred from done_when exist." (Table 1, report phase)；Algorithm 2: "if verification or artifact gates remain open then Schedule a follow-up wakeup ... else Allow completion" |

### Capability Placement（重点核查）
- **P1（是否显式讨论"能力该放哪"）**：**是**，且是论文核心。最凝练的归属声明：
  > "the model reasons and chooses among structured actions, while the runtime owns the procedural invariants." (Sec 1)
  > "natural language remains useful for task-specific reasoning, but reusable procedure is represented as compact interfaces, executable policy, and stateful control." (Sec 3.2)
  > 判据：**可复用过程** → 可执行运行时对象（schemas/executors/hooks/state）；**任务特定的语义推理** → 模型。并指出 schema 级工具接口不够："a typed action is not yet a formal skill: phase order, recovery state, side-effect policy, and completion gates are typically left to prompts or outer orchestration." (Sec 2.2)
- **P2（是否讨论 Skill↔Harness 能力迁移/职责重分配）**：**是**，论文本质就是把 Skill 里的过程知识从 prompt 文本迁移进 runtime-executable 对象。
  > Abstract: "By moving reusable procedure from repeated prompt text into executable state machines and hook policies, Formal Skill gives agents a token-efficient and enforceable control surface." (Abstract)
  > 贡献声明："moves procedural knowledge from long natural-language prompts into JSON metadata and action schemas, reliable Python executors, hook-governed control loops, Formal Skill routing, and skill-local runtime state." (Sec 1)
  > 具体迁移项（Sec 3.2 对应三类失败模式）：token-heavy manuals → compact state-conditioned guidance；ambiguous instructions → schemas and hook policies；soft constraints → executable checks；implicit recovery → observable state machine。
  > 注意与 SIGIL 的差异：Formal Skill 不是把 skill 编译进一个统一 harness 程序，而是把 skill **重定义为 runtime-native 插件**——过程逻辑（hooks/executors/state schema）随 skill 打包，但由通用 runtime 执行。
- **P3（三对边界的划分）**：
  - **确定性机制 vs 模型判断**：**显式讨论**。executors = "deterministic validation and bounded side effects"；hooks = "small deterministic boundary program"；模型 = "reasons and chooses among structured actions" (Sec 1, 3.2, 3.5)。"Instead of asking the model to follow a repair order, CodeRepairOps changes tool visibility by phase. Instead of asking the model not to edit protected files, the patch tool and pre-tool hook reject unsafe edits. Instead of asking for verification before completion, after-response and after-tool hooks keep the session alive until verification and artifact gates pass." (Sec 3.5)
  - **运行时职责 vs 任务流程**：**显式讨论**且有细微差别。通用运行时职责（路由、hook 执行、状态持久化、会话管理）归 runtime；但 skill 级工作流（phase order、recovery、completion gates）归 **Formal Skill 对象的 hooks/state**——即"任务流程"从 prompt 移进了 skill 的可执行组件，但仍由 runtime 执行。这是一种"skill 自带运行时控制逻辑"的 placement，区别于 SIGIL 的"编译进统一 harness"。
    > "FairyClaw's role is not to add another long system prompt, but to provide the concrete runtime services that a Formal Skill requires" (Sec 3.4)
  - **通用能力 vs 项目专属能力**：**显式区分**。runtime 保留 "always-available orchestration tools"（通用），领域特定能力作为 routed Formal Skills（项目/领域专属）按任务暴露：
    > "FairyClaw separates always-available orchestration tools from domain-specific Formal Skills." (Sec 3.4)
    > "routing metadata that determines when the skill should be exposed to a task or subtask." (Sec 1)

### 局限与未解决问题
- **L1（论文明确承认的局限/未来工作）**：
  1. **Authoring bar 提高**（最明确的自承局限）：
     > "Formal Skill raises the authoring bar because the skill creator must specify JSON metadata, implement reliable Python actions, and sometimes design state transitions enforced by hooks. We view this as a practical cost rather than a conceptual objection." (Sec 3.2)
  2. 提出 bootstrapping 路径（用 LLM 把 informal skill 编译成 formal 组件）但**未实现/未评测**：
     > "an informal skill can itself become the source artifact from which an agent synthesizes the corresponding formal components ... Formal Skill can support a bootstrapping path" (Sec 3.2)
  3. 任务级结果不泛化声明：
     > "These task-level results should not be interpreted as a claim that every task is solved by CodeRepairOps." (Sec 4.3)
  4. 实验时关闭了上下文压缩以隔离变量：
     > "FairyClaw's automatic context-compression mechanism before reaching the maximum context window was disabled. The observed token reduction therefore comes from routed Formal Skills ... rather than from aggressive transcript compression." (Sec 4.2)
  5. （无形式化正确性/不变量保持证明——仅声明 gates 由 hook 强制。）
- **L2（本研究视角下未解决的问题，分析性判断）**：
  - 与 SIGIL 互补的缺口：Formal Skill 规定了"formal 组件应长什么样"，但**没有提供从 SKILL.md 自动生成 formal 组件的编译器**（只提出 bootstrapping 设想）；SIGIL 提供了编译器但不规定 hook/state 这种运行时控制抽象。
  - 只深度评估了一个 skill（CodeRepairOps），skill 多样性不足；未给出"哪些过程值得被 formalize"的事前判据。
  - hooks/executors/state schema 的正确性依赖人工/LLM 编写，无形式化验证其不变量保持。
  - 不涉及"skill 修订后 formal 对象如何同步"的增量机制。

### 与本研究的关系
- **O1（重叠部分）**：Formal Skill 是"把 Skill 里的东西**搬进** Harness 运行时"的另一条路线——不是编译进统一程序，而是把 skill 重定义为 runtime-native 可执行对象（executors/hooks/skill-local state），由通用 runtime 执行。它对本研究的价值在于：给出了**运行时控制机制落点的具体分类**（tool visibility、policy checks、continuation/gates 都通过 hooks 落在 runtime，但策略内容随 skill 走），并显式区分了通用 orchestration（runtime）vs 领域专属 skill（routed plugin）。它与 SIGIL 共同框定了 Skill→Harness 能力迁移的两种范式。
- **O2（最值得 Related Work 引用的 1–2 条原文引语）**：
  1. 能力归属总纲（Sec 1）：
     > "the model reasons and chooses among structured actions, while the runtime owns the procedural invariants." —— 可作为"运行时拥有过程不变量，模型负责推理"的代表引语。
  2. 迁移主张（Abstract）：
     > "By moving reusable procedure from repeated prompt text into executable state machines and hook policies, Formal Skill gives agents a token-efficient and enforceable control surface."
  3. （备选）界定缺失层（Sec 2.2）：
     > "a typed action is not yet a formal skill: phase order, recovery state, side-effect policy, and completion gates are typically left to prompts or outer orchestration." —— 用于 Related Work 论证"仅工具结构化不够，还需 skill 级运行时控制"。

### 整体定位（3–5 句）
Formal Skill 属于"把 Skill 重定义为 runtime-native 可执行对象"的运行时契约派，是 Skill→Harness 能力迁移的第二条路线（区别于 SIGIL 的编译路线）。它的核心归属判据是：可复用过程 → schemas/executors/hooks/skill-local state（运行时可强制执行），任务特定语义推理 → 模型；并显式区分通用 orchestration（runtime）与领域专属能力（routed skill）。它最有价值的贡献是把运行时控制机制（工具可见性、权限检查、完成门控、恢复）具体化为可由 skill 携带、由 runtime 执行的 hook/state 抽象。自承局限是 authoring bar 高，且未提供从 informal skill 自动 formalize 的编译器（留作 bootstrapping 未来工作）——这恰是它与 SIGIL 的互补点。

---

## 两篇对照速览（Capability Placement 视角）

| 维度 | SIGIL (2607.27309) | Formal Skill (2605.19604) |
|---|---|---|
| 迁移方向 | Skill 文本 → **编译**成统一 harness 程序（Jac） | Skill 文本 → **重定义**为 runtime-native 插件（schemas/executors/hooks/state） |
| 归属判据 | procedural structure → 确定性代码；semantic decision / open subprocedure → 模型 | 可复用过程 → 可执行运行时对象；任务特定推理 → 模型 |
| 确定性 vs 模型判断 | 显式，量化为"结构编码占比"（72–84%） | 显式，executors/hooks 为确定性边界程序，模型选动作 |
| 运行时职责 vs 任务流程 | 任务流程结构由 harness 强制；语义留模型 | 通用运行时服务归 runtime；skill 级流程归 skill 的 hooks/state（runtime 执行） |
| 通用 vs 项目专属 | 未讨论 | 显式区分（always-available orchestration vs routed domain skill） |
| 运行时控制落点 | 编译进 harness 程序结构（路径排除、条件门控） | hooks + skill-local state（gates 阻止完成、phase 过滤工具、失败回退） |
| R1 最高等级 | ④ 结构强制不变量（但不保证语义正确） | ④ gates/hooks 强制不变量 + ③ 提供全部 hook 实现 |
| 互补缺口 | 无运行时恢复/通用沙箱；无事前归属判据框架 | 无自动编译器（仅 bootstrapping 设想）；只评 1 个 skill |
