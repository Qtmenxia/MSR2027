# Task 1 交付：Skill–Harness 职责边界 —— 相关工作对照与研究空白分析

> 研究主题：*Where Do Agent Capabilities Belong? A Mining Study of Skill–Harness Responsibility Boundaries*（MSR 2027 Mining Challenge，数据集 GitSkills）
> 范围：7 篇核心论文的定向精读与对照，重点核查 **Capability Placement**（能力应归属于 Harness-native / Skill-native / Tool-Action / Project Configuration）是否已被研究，避免把已有结论误认为空白。
> 证据等级：7 篇均获取全文（arXiv HTML/PDF；Skill VM 用 arXiv 预印本 2604.03088 与 SOSP 版作者/摘要一致交叉验证）。所有引语保留英文原文并标注位置。逐篇原始提取见同目录 `paper_*.md`。

---

## Part A — 相关工作对照表

### A.1 七篇论文总览

| # | 论文 | 类型 | 与 placement 的关系 |
|---|---|---|---|
| 1 | Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents（arXiv:2609.00006，Barbaste 等，2026-07） | 11 个生产 harness 的源码解剖实证 | 显式（分散）讨论 placement 与能力迁移 |
| 2 | Harnessing Agent Skills: Architectural Patterns and a Reference Architecture（arXiv:2606.20631v2，Xia 等，2026-11） | multivocal review + 四层参考架构 | **最系统化**的责任分配框架 |
| 3 | SIGIL: Skill Compilation for Reliable and Efficient Agent Execution（arXiv:2607.27309v3，Dantanarayana 等，2026-09） | 编译器+运行时系统 | **直接做** Skill→Harness 能力迁移 |
| 4 | Formal Skill: Programmable Runtime Skills…（arXiv:2605.19604，Zhang 等，2026-05） | 运行时抽象+实现 FairyClaw | **直接做** Skill→runtime 能力迁移（另一条路线） |
| 5 | Skill VM: Write Once, Run Everywhere Efficiently（SOSP'26，DOI 10.1145/3830418.3843874；arXiv 预印本 2604.03088，Chen 等） | 编译+运行时系统+大规模实证 | **最接近** placement，但把 harness 能力当外生给定 |
| 6 | SkillsBench: Benchmarking How Well Agent Skills Work…（arXiv:2602.12670v4，Li 等，2026-06） | 基准评测（87 任务×18 配置） | 预设分工，不研究 placement |
| 7 | How Agent Skills Evolve: A Large-Scale Empirical Study of Skills on GitHub（arXiv:2611.04456，Huang 等，2026-11） | GitHub 大规模 skill 演化实证（84,200 skills） | **不研究** placement；与本研究方法最接近 |

### A.2 逐篇对照（研究问题 / 方法 / 发现 / 重叠 / 未解决 / 关键引用）

**① Harness Engineering**
- **研究问题**：为 harness engineering 建立首个基于生产源码的参考解剖——harness 是什么、由什么构成、主流实现如何差异，以及类别走向（Sec 1）。
- **核心方法**：对 11+1 个系统做源码解剖，钉在 2026-07 release/commit，其中 8 个保留 4 月快照做纵向 diff；以七个子系统为分析维度（Sec 2.3 Table 1）。
- **主要发现**：定义 harness = "everything except the model" 的运行时，解剖为 loop / LLM integration / tools & actions / memory & context / safety & permissions / orchestration / extensibility 七子系统；SKILL.md 采纳率 9/11 超过 MCP 8/11；"behavioral policy is moving from the prompt … to configuration"（Sec 14.5）；2026 上半年完成 tool→platform 转向。
- **与本研究重叠**：Sec 12.5 对 skill 定义、加载/激活/门控；Sec 16.8 Rec 14 的 Skills-vs-MCP placement；Sec 14.5 政策从 prompt 到 config 的迁移——可作为 Harness 侧能力清单与"能力迁移已有证据"的先验。
- **尚未解决（与本研究相关）**：无统一 placement 决策矩阵（Rec 14 只点 Skills vs MCP，子系统只描述现状）；未研究 Skill↔Harness 迁移的触发条件与代价；未触及 project-specific vs 通用能力边界判定；描述性为主，无 placement 选择的因果/性能验证（作者自承未做 head-to-head，Sec 15.6）。
- **重点引用**：
  - placement 显式陈述：*"Use Skills for capability templates (workflows, domain knowledge, procedural recipes) and MCP for external integrations …"* —— `(Sec 16.8, Recommendation 14)`
  - 能力迁移：*"behavioral policy is moving from the prompt (where the model reads it) to configuration (where the platform enforces it)"* —— `(Sec 14.5, Observation 3)`
  - harness 定义：*"An agent is a model plus a harness. The harness is everything except the model …"* —— `(Sec 2.1)`

**② Harnessing Agent Skills**
- **研究问题**：识别 agent skill harnessing 的架构模式，并把责任组织成显式连接的参考架构（Abstract）。
- **核心方法**：multivocal literature review（36 个 practitioner 系统 + 51 篇论文）→ 提炼 10 个 pattern → 构建四层 RA（Supply Chain / Mediation / Execution Control / Evidence & Feedback + Policy/Configuration、Identifier 两个 substrate）→ 8 系统映射 + 2 个聚焦应用评估。
- **主要发现**：RA 把 skill-harnessing 责任分四层并声明边界：*"separating artefact identity from participation, participation from action permissions, and evidence capture from judgements based on it"*（Sec 5.1）；Evidence & Feedback 层是短板（14/15 partial/unestablished）；同一 allowed-tools 字段在不同 harness 权限效果不同（Sec 6.4）。
- **与本研究重叠**：Sec 2.1 对 skill artefact / skill-in-use / skill-mediated behaviour 的三分定义；Sec 4.2 Skill–Execution Authority Separation；四层 RA 与 Policy/Configuration substrate——可作为 skill-harnessing 责任的参照坐标系与"能力不该放哪"的强先验。
- **尚未解决**：RA 按四层组织而非 {Harness/Skill/Tool/Config} 四象限，未给出跨层 placement 决策表（仅"授权不放 skill"一条强约束）；未研究能力迁移的条件与代价（P2 仅部分）；映射是 documentary 级，对真实运行时行为覆盖有限；未涉及项目专属 skill 与通用 harness 能力的重叠/冲突判定。
- **重点引用**：
  - 责任分离原则：*"separating permission determination from enforcement and routing persistent revisions through acceptance … distinguishing skill-specific decisions from shared harness mechanisms"* —— `(Abstract)`
  - 授权边界：*"Separate skill-exposed behavioural guidance from the policy decision governing capability use … At action time, the host determines the applicable permissions"* —— `(Sec 4.2, "Skill–Execution Authority Separation")`

**③ SIGIL**
- **研究问题**：自然语言 skill 由运行时模型自行解释步骤/排序/停止条件，导致遵循度不稳定、token 高（Sec 1）。
- **核心方法**：Skill Compilation——编译期模型从 skill 文本抽取 source-grounded requirements，用 AIS 表示并组织成 AG-IR（typed control/data-flow graph），经 validation-and-repair 后**确定性 lowering** 成可执行 Jac harness，全程不再 reinterpret skill，保留留给模型的决策。
- **主要发现**：11 个合规技能上，编译后 harness 跨 4 模型达 100% mean Skill Adherence（直接执行 SKILL.md 仅 26–54%）；3/4 模型 token 降 21–45%；SkillsBench 通过率绝对提升 3.5–35.7pp。
- **与本研究重叠**：是"把 Skill 里的过程**编译进** Harness 运行时"最直接案例；用 AIS 三类执行类型 + "结构编码占比"（72–84%）量化职责从 Skill→Harness 的迁移判据——提供了一套把能力迁移形式化（AIS/AG-IR）并度量（mandate realization）的语言。
- **尚未解决**：未给出"某项能力**事前**应放 Skill 还是 Harness"的判据框架（判据是编译期事后抽取）；未讨论通用 vs 项目专属归属；运行时无通用恢复/重试/沙箱；不保证语义正确性（*"does not guarantee correct PHI identification"*，Sec 2.1）；编译成本未计入。
- **重点引用**：
  - 归属总纲：*"an agent harness can enforce the skill's required steps and ordering, while the model handles the semantic decisions required by the task"* —— `(Sec 1)`
  - 迁移主张：*"Skill Compilation, which translates the procedure prescribed by an authored skill into an executable harness while preserving decisions left to the model"* —— `(Abstract)`

**④ Formal Skill**
- **研究问题**：现有 skill 的过程是模型读的长自然语言文档；schema 级工具接口只结构化单个动作，不定义拥有 phase order / recovery / completion 的 skill 级工作流（Sec 1）。
- **核心方法**：把可复用能力从纯自然语言产物转成结构化可执行对象（5 组件：JSON metadata + action schemas / reliable Python executors / lifecycle hooks / skill-local runtime state / routing metadata），在事件驱动运行时 FairyClaw 中执行。
- **主要发现**：Harness-Bench 上 6 harness 中均分 0.690（gpt-5.4 组第 1）；每任务 token 比其他 5 个均值低约 48%。
- **与本研究重叠**：是 Skill→Harness 能力迁移的第二条路线（不编译进统一程序，而把 skill 重定义为 runtime-native 插件，由通用 runtime 执行）；给出运行时控制机制落点的具体分类（工具可见性、权限检查、完成门控、恢复都通过 hooks 落在 runtime，但策略内容随 skill 走）；显式区分通用 orchestration（runtime）vs 领域专属 skill（routed plugin）。
- **尚未解决**：未提供从 SKILL.md 自动生成 formal 组件的编译器（仅提出 bootstrapping 设想未实现）；只深度评估了 1 个 skill，多样性不足；未给出"哪些过程值得被 formalize"的事前判据；hooks/state schema 的正确性无形式化验证；authoring bar 高（作者自承，Sec 3.2）。
- **重点引用**：
  - 归属总纲：*"the model reasons and chooses among structured actions, while the runtime owns the procedural invariants"* —— `(Sec 1)`
  - 迁移主张：*"By moving reusable procedure from repeated prompt text into executable state machines and hook policies, Formal Skill gives agents a token-efficient and enforceable control surface"* —— `(Abstract)`
  - 界定缺失层：*"a typed action is not yet a formal skill: phase order, recovery state, side-effect policy, and completion gates are typically left to prompts or outer orchestration"* —— `(Sec 2.2)`

**⑤ Skill VM (SkVM)**
- **研究问题**：同一 skill 在不同 model–harness 上行为不一致，根因是静态 skill 与底层 model/harness 能力的不匹配（Abstract / §1）。
- **核心方法**：把 skills 视作 code、LLMs 视作异构处理器；将 skill 需求分解为 26 种 primitive capabilities（4 类，各带熟练度等级），离线测量每个 model–harness pair 的 capability profile；AOT 编译器做 capability-based compilation（compensation/substitution）、environment binding、concurrency extraction；运行时 JIT 优化（adaptive recompilation + code solidification）。
- **主要发现**：SkVM-optimized skills 在每个 model–harness 组合上得分最高，平均完成率 +15.3%，跨 harness 分差从最多 13 分缩至 ≤5 分；token 节省最高约 40%；code solidification 带来 19–50× 延迟下降。
- **与本研究重叠**：目前**最接近** capability placement 的工作——把 skill 需求分解为 primitive capabilities、测量 model–harness 支持度、并实证把环境诊断/重复代码生成/并发调度从模型侧迁移到确定性代码。可复用其 primitive-capability taxonomy 与迁移模式作为最接近的 prior framing；它也用 SkillsBench 评估。
- **尚未解决**：把 harness 能力当作外生画像给定，**不回答"某能力该不该内置进 harness"**，也不提供 harness-native / skill-native / project-config 的归属决策原则；capability profile 测的是 model–harness 联合支持度，**不分解能力来自模型还是 harness**，也不识别 skill 编码职责与 harness 已提供职责的重叠；无内部 completion-verification 不变量（失败靠外部 judge / human feedback）；只覆盖 terminal/容器化任务，缺项目配置层。
- **重点引用**：
  - placement 命门：*"we decompose a skill's requirements into a set of primitive capabilities, and measure how well each model-harness pair supports them"* —— `(Abstract)`
  - 确定性边界：*"Semantic independence: a primitive capability concerns structural correctness, rather than whether the output is insightful or well-argued"* —— `(§4.1.1)`
  - 职责迁移：*"shifts environment dependency installation from the LLM execution phase to pre-execution preprocessing, allowing the LLM to focus solely on skill logic"* —— `(§6.6)`

**⑥ SkillsBench**
- **研究问题**：没有基准系统回答"Skill 实际帮了多少、何时失败"，现有基准把 model/harness/augmentation 效果折叠进一个 pass rate（§1）。
- **核心方法**：87 任务/8 领域，每个任务是自包含容器化单元（instruction + Docker 环境含 skills/ 子目录 + oracle 解 + 确定性 pytest verifier）；配对评测 matched no-Skills vs curated-Skills，跨 18 个 model–harness 配置；完成验证用确定性 pytest，不用 LLM-as-judge。
- **主要发现**：curated Skills 平均 +16.6pp；*"Skill efficacy is therefore an empirical property of a specific agent stack rather than a universal constant"*；*"Harness choice materially changes how the same model uses Skills"*（Finding 3）；缺 fallback / 过重的 skill 会反噬（13/87 任务 skills 反而有害）。
- **与本研究重叠**：给出 Skill / Harness 的操作性边界定义；用实证证明 harness 是决定 skill 收益的关键中介（Finding 3）；把完成验证明确放在 harness 侧确定性程序中（不在 skill 内）——为 placement 研究提供经验锚点。
- **尚未解决**：作为基准**不研究 placement**，不回答能力该放 skill 还是 harness，也不研究职责重叠或迁移；skill=流程知识、harness=执行/验证的分工是**预设而非论证**；仅覆盖 terminal/容器化任务。
- **重点引用**：
  - harness 中介收益：*"the harness's discovery, prompting, execution, and tool-use loop mediate realized benefit"* —— `(§5.1.1, Finding 3)`
  - 确定性验证在 harness 侧：*"test-script is the only strategy the 87 tasks use, which keeps the measurement free of LLM-as-a-judge variance"* —— `(Appendix C.4)`

**⑦ How Agent Skills Evolve**
- **研究问题**：skill 在开源仓库中如何演化——组成如何、多久演化一次、改了哪些组件、变更模式与动机是什么（4 个 RQ，Sec I）。
- **核心方法**：采集 2025-09 ~ 2026-04 GitHub，得 84,200 skills / 7,776 repos / 750,898 commits；人工建组件分类法（Metadata / Workflow[Execution,Verification,Recovery,Format] / Knowledge / Resources / Others）+ 变更模式/动机分类法，用 LLM（DeepSeek-V4-Flash）大规模自动标注。
- **主要发现**：仅 35.2% skill 含 verification、49.6% 含 recovery，可靠性受关注少；频繁演化集中在 project-coupled skills（86.9% 含项目专属资源）；冗余是实际维护问题（13.13% 变更是清理/简化）；安全变更风险下降有限。五条 implications 主张 execution-contract skill design、JIT 更新、模式引导增强等。
- **与本研究重叠**：同为 GitHub 大规模 skill 挖掘，方法与数据高度可比（可复用其 SkillEMP 数据集）；其组件分类法（尤其把 Verification/Recovery 归入 Workflow）为识别"skill 中出现了哪些运行时职责"提供现成标签与基线（35.2% / 49.6%）；project-coupled 现象是"通用 vs 项目专属"轴的经验起点。
- **尚未解决**：**不研究 placement/migration**——把 verification/recovery 默认划归 skill（execution-contract design），从未比较 harness-native/tool/project-config 替代位置；未测量单个 skill 内的职责混合（duty mixing）与 co-occurrence；未把 verification/recovery 重新框定为"运行时职责泄漏/缺失"；无 harness ground-truth 模型，**无法判断 skill 内容与 harness 原生能力的重叠**（其 redundancy 仅指 skill 内部/跨 skill 文本冗余）；不区分确定性代码 vs 模型判断；辅助文件（scripts/config）内容未分类（可能低估 skill 内运行时职责真实比例）。
- **重点引用**：
  - 运行时职责在 skill 侧缺位：*"only 35.2% of skills include verification steps, and only 49.6% include recovery instructions … existing skills often lack support for reliable execution"* —— `(Sec IV-A1, Fig 5)`
  - 项目耦合：*"frequent evolution is concentrated in a small subset of complex and project-coupled skills … 86.9% … include … project-specific resources"* —— `(Findings 2, Sec IV-A2)`
  - （靶子）默认 placement=skill：*"define execution-contract schemas that include expected outputs, validation criteria, and recovery actions"* —— `(Sec V-B)`

### A.3 逐篇职责定义 / 交互方式 / 执行主体速览

> 对应原始要求"重点分析每篇对 Skill 与 Harness 职责的定义、两者交互方式、能力执行主体"。完整带引语的逐篇提取见 `paper_*.md`；此处为主文档自洽而汇总。

| 论文 | Skill 侧职责（归给 Skill 的） | Harness/runtime 侧职责（归给 Harness 的） | Skill–Harness 交互方式 | 执行主体划分 |
|---|---|---|---|---|
| ① Harness Engineering | capability packages / skill manifests：workflows, domain knowledge, procedural recipes（Rec 14, Sec 12.5） | 七子系统（loop/LLM/tools/memory/safety/orchestration/extensibility）；behavioral policy→configuration（Sec 2.3, 14.5） | skill loading / activation / gating + prompt 注入（Sec 12.5） | operational concerns→scaffold 确定性；task completion→model（Sec 15.2/15.5） |
| ② Harnessing Agent Skills | skill artefact / skill-in-use / skill-mediated behaviour：行为指导、能力声明（Sec 2.1, 4.2） | host：权限决定与执行强制、执行控制、证据采集；Policy/Configuration、Identifier 两个 substrate（Sec 4.2, 5.1） | Mediation 层：loading / activation / routing / policy resolution；Sec 4.2 授权边界 | host 授权/强制/独立 verifier 与模型解释解耦；评估独立于模型行为（Sec 7.2） |
| ③ SIGIL | 自然语言 procedure：steps / ordering / stop conditions（Sec 1） | 编译后 Jac harness：确定性控制流、排除禁止路径、条件门控（Sec 2-3） | 编译：AIS→AG-IR→lowering；运行时不再 reinterpret skill（Sec 3） | procedural structure→harness 确定性代码；semantic decisions / open subprocedure→模型（Sec 1, A.1） |
| ④ Formal Skill | 可复用过程：JSON schemas / Python executors / lifecycle hooks / skill-local state / routing（Sec 2） | FairyClaw runtime：事件分发、hook 执行、不变量强制（Sec 3） | routing metadata + lifecycle hooks + event-driven dispatch（Sec 3.1） | 模型 reason/choose among structured actions；runtime owns procedural invariants（Sec 1）；通用 orchestration(runtime) vs 领域 skill(routed) |
| ⑤ Skill VM | 可编译 NL 程序；需求→26 primitive capabilities（§1, §4） | model–harness 执行环境；其能力被 profile 测量（**外生给定**，不讨论该不该内置）（§3） | AOT 编译 + JIT；environment binding；capability compensation / substitution（§5-6） | 结构正确性→确定性代码；洞察质量→模型（§4.1.1）；env 诊断/代码生成/并发→运行时（§6） |
| ⑥ SkillsBench | 流程知识包（容器内 skills/ 子目录）（§1, App B） | harness：discovery / prompting / execution / tool-use loop + 确定性 pytest verifier（§5.1.1, App C.4） | harness 加载 skill；容器化自包含环境（§3） | 完成验证=确定性 test-script（harness 侧），排除 LLM-as-judge（App C.4） |
| ⑦ How Agent Skills Evolve | 组件：Metadata / Workflow(**含 Verification、Recovery**) / Knowledge / Resources；默认把 verifier/recovery 放 skill（Sec II, V-B） | **未定义 / 不研究 harness** | 未讨论 skill–harness 交互 | 未区分确定性代码 vs 模型判断（仅用 LLM 做组件自动标注） |

---

## Part B — 跨论文综合分析

### B.1 关键核查：是否已有论文直接研究 Capability Placement 或 Skill↔Harness 能力迁移？

**结论先行：有论文"讨论"甚至"实现"能力归属与迁移，但没有任何论文从真实仓库的 Skill 一侧做经验性挖掘来测量职责的实际分布与重叠。** 这正是本研究的空白，且不是伪空白。

把 7 篇按"对 placement/migration 的贡献强度"分层：

| 层级 | 论文 | 对 placement 的处理 | 对 Skill↔Harness 迁移的处理 |
|---|---|---|---|
| **规范层（应当怎样）** | Harness Engineering | 显式但分散：Rec 14 给 Skills-vs-MCP 准则；七子系统描述 harness-native；policy→config（Sec 14.5） | 是：记录 policy 从 prompt 迁到 config、agent-authored skills（轨迹→skill 包）、harness-framework 合并 |
| | Harnessing Agent Skills | **最系统化**：四层 RA 本身就是责任分配框架；Sec 4.2 强约束"授权不放 skill" | 部分：run evidence→skill 反馈演化；责任可委托共享 harness 服务；未把类别迁移当设计杠杆 |
| **实现层（演示一条迁移路径）** | SIGIL | 是：procedural structure→harness 确定性代码；semantic decision→模型 | **是（论文即迁移）**：编译 skill→harness 程序 |
| | Formal Skill | 是：可复用过程→runtime 可执行对象；任务推理→模型；显式分通用 orchestration vs 领域 skill | **是（论文即迁移）**：prompt 文本→可执行状态机/hook 策略 |
| | Skill VM | 部分：primitive capability 词汇 + model–harness 画像，但 harness 能力外生给定，仅做 skill 侧补偿/替换 | 是：env 诊断、重复代码生成、并发调度从模型/skill 迁到确定性运行时 |
| **评测/经验层（测量但不论证）** | SkillsBench | 否：预设 skill=流程、harness=执行/验证 | 否：固定分工 |
| | How Agent Skills Evolve | 否：把 verification/recovery 默认划归 skill | 否：研究 skill 自身纵向演化，不碰边界 |

**重要判读（避免误判空白）：**
1. **"能力该放哪"这个问题本身已经被提出并有规范性答案**——Harnessing Agent Skills 的四层 RA、Harness Engineering 的 Rec 14、SIGIL/Formal Skill 的"过程→确定性代码、语义→模型"判据，都已回答了一部分。**本研究不能声称"首次提出 placement 问题"**。
2. **Skill→Harness 的能力迁移已被多条路线实现并评测**（SIGIL 编译、Formal Skill runtime 对象、SkVM 编译+JIT）。**本研究不能声称"首次发现能力可以在 Skill 与 Harness 间迁移"**。
3. **真正未被覆盖的是经验性的、Skill 侧的、与 Harness 对照的 placement 图景**——见 Part C。

### B.2 三种职责划分方式的现有处理

| 划分维度 | 已有研究的处理 | 成熟度 | 对本研究的含义 |
|---|---|---|---|
| **① 确定性机制 vs 模型判断** | 7 篇中 6 篇显式划分（SIGIL 量化为"结构编码占比"72–84%；Formal Skill 的 executors/hooks="deterministic boundary program"；SkVM 的"结构正确性 vs 洞察质量"；Harness Engineering 的 scaffold-vs-model frontier；Harnessing Agent Skills 的 host 授权/独立 verifier 与模型解耦；SkillsBench 的确定性 test-script 排除 LLM-judge）。仅 How Agent Skills Evolve 未以此为轴。 | **高（最成熟的轴）** | 不应重新发明此划分；本研究应**沿用**它作为标注维度之一（区分 skill 中"要求运行时保证不变量"vs"交给模型判断"），但把它从系统论文的规范主张落到真实 skill 的经验测量上。 |
| **② 运行时职责 vs 任务流程** | 混乱且欠发展。Harness Engineering 注意到边界**正在消失**（*"The agent loop is the workflow engine"*，Sec 14.1 Signal 3）；Harnessing Agent Skills 未把 workflow 单列为层；SIGIL 把流程结构交给 harness、语义留模型；Formal Skill 把 skill 级流程放进 skill 的 hooks/state（runtime 执行）；**How Agent Skills Evolve 直接把 Verification/Recovery 折叠进 Workflow 组件**（不区分二者）。 | **低（本研究可贡献）** | 这是最有价值的切入轴。真实 skill 中"任务流程"与"运行时控制（验证/恢复/状态/权限）"是否被打包混合、混合到什么程度，现有工作没有量化过。 |
| **③ 通用能力 vs 项目专属能力** | 均有触及但无决策准则。Harness Engineering 有 scope 分层（workspace/user/built-in）但未上升为原则；Harnessing Agent Skills 有 Skill Scope Cascade；Formal Skill 显式分 always-available orchestration（通用）vs routed domain skill（专属）；SkVM 有通用 26 primitives vs 具体 skill 需求（无项目配置层）；SkillsBench 要求 task-class 通用性；How Agent Skills Evolve 识别 project-coupled skills（仅从演化频率角度）。 | **中（有现象，无判据）** | 本研究可经验测量"项目专属配置（路径/构建命令/环境变量）与通用任务知识在同一 skill 中的混合程度"，并讨论其是否应拆到 project configuration 层——现有工作都没做这个测量。 |

### B.3 运行时控制机制落点汇总（R1，七篇对照）

| 运行时控制机制 | Harness Engineering | Harnessing Agent Skills | SIGIL | Formal Skill | Skill VM | SkillsBench | How Skills Evolve |
|---|---|---|---|---|---|---|---|
| Tool Dispatch | Harness ③ | Harness ①④ | Harness ③ | Skill hooks + Runtime ③④ | Harness ②③ | Harness ② | Skill 侧指令 ② |
| State/Checkpoint | Harness ③ | 未单列 | Harness ③ | Skill-local state + Runtime ③④ | Runtime ①② | Harness ② | 未提及 |
| Recovery | Harness ③ | Harness(可选) ① | 仅编译期 ③ | Skill hooks ③④ | Runtime+Harness ③④ | 评估层 ① | **Skill 侧** ①②（仅 49.6% 含） |
| Permission/Sandbox | Harness ③④ | Harness ①④ | Harness ④(结构) | Skill hooks ③④ | Harness ① | Harness ②③ | 未作为机制讨论 |
| Trace/Observability | Harness ③ | Harness ① | 评测侧 ② | Runtime ③ | Runtime ③ | Harness ③ | Skill 元数据 ① |
| Context/Memory | Harness ③ | Harness ① | Harness ③ | Skill + Runtime ③ | Harness ② | Harness ①② | 运行时上下文 ① |
| Completion Verification | Harness ③④ | Harness(可选) ①④ | Harness ④(结构) | Skill gates + Runtime ④ | 无内部 ① | **Harness 侧** ③④ | **Skill 侧** ①②（仅 35.2% 含） |

> 读法：③=提供实际实现，④=要求运行时保证不变量，②=要求 Agent/Harness 执行，①=仅提及/规定。
> **关键观察**：How Agent Skills Evolve 把 Recovery 与 Completion Verification 定位在 **Skill 侧**（作为 workflow 子组件的自然语言指令），而 SkillsBench 把 Completion Verification 固定在 **Harness/任务包侧**（确定性程序，不在 skill 内），SIGIL/Formal Skill 则把它变成 **Harness/runtime 的结构或 hook 强制**。同一职责在不同工作中落点完全不同——这本身就说明"职责该落在哪"是一个开放且有经验变异的问题，是本研究的直接动机。

### B.4 四象限 Capability Placement 覆盖核查

> 原始要求点名的四个归属类别：Harness-native / Skill-native / Tool-Action / Project Configuration。下表逐篇核查**是否显式讨论**该类归属（✅显式 / ⚠️部分或隐含 / ❌未讨论），用以判断"是否已有论文系统研究 placement"。

| 论文 | Harness-native | Skill-native | Tool/Action | Project Configuration |
|---|---|---|---|---|
| ① Harness Engineering | ✅ 七子系统（Sec 2.3） | ✅ Rec 14 capability templates | ✅ MCP=外部集成（Rec 14, Sec 12.5） | ✅ policy→config（Sec 14.5, 16.6）— 但仅分散陈述，无统一决策准则 |
| ② Harnessing Agent Skills | ✅ Execution Control + host 强制（Sec 4.2, 5） | ✅ skill 指导/声明（Sec 2.1） | ⚠️ tools 作为 action，但未单列为 placement 选项 | ✅ Policy/Configuration substrate（Sec 5.1）— 但未给判定准则 |
| ③ SIGIL | ✅ 编译进 harness 程序（Sec 3） | ✅ 语义决策留 skill/model（Sec 1） | ⚠️ 工具作为调用节点，未讨论归属 | ❌ 未讨论项目配置 |
| ④ Formal Skill | ✅ runtime 不变量（Sec 1） | ✅ 任务特定推理（Sec 1） | ✅ action schemas/executors（Sec 2） | ❌ 未讨论项目配置（仅 workspace-global vs routed） |
| ⑤ Skill VM | ⚠️ harness 能力**外生给定**，不讨论该不该内置（§3） | ✅ skill 需求→primitives（§4） | ✅ 部分 primitive 对应工具调用 | ❌ 明确缺项目配置层 |
| ⑥ SkillsBench | ✅ verifier 在 harness/任务包（App C.4） | ✅ skill=流程知识（§1） | ✅ 工具在 harness tool-use loop（§5.1.1） | ❌ 未涉及（容器化自包含） |
| ⑦ How Agent Skills Evolve | ❌ 不研究 harness | ⚠️ 默认 verifier/recovery 归 skill（Sec V-B） | ❌ 未讨论 | ⚠️ 观察到 project-coupled skills（Sec IV-A2），但不讨论 placement |

**核查结论**：
- **没有任何一篇论文在这 4 个象限之间给出系统的 placement 决策框架**。①② 触及全部 4 类但只是分散陈述/架构分层，未上升为"某项能力该选哪一类"的判定准则；③④⑤ 只覆盖 2–3 类；⑥⑦ 更弱。
- **Project Configuration 是覆盖最弱的象限**——仅 ①② 触及（且无准则），其余 5 篇全部未讨论。这与 B.2 ③"通用 vs 项目专属无判据"相互印证，说明项目专属能力的归属是现有工作的共同盲区。
- 因此，"是否已有论文直接研究能力归属"的答案是：**有零散的规范性主张和单点的迁移实现，但没有系统的、带经验测量的 placement 研究**——这确认了本研究的空白是真实的，不是把已有结论误当空白。

---

## Part C — 研究空白分析（≤2 页）

### C.1 已有研究已经覆盖、本项目**不应重复**的

1. **"能力该放哪"的规范性框架已经存在**：Harnessing Agent Skills 的四层参考架构（Sec 5）与 Skill–Execution Authority Separation 原则（Sec 4.2）、Harness Engineering 的七子系统解剖与 Rec 14（Sec 16.8），已经给出了"授权/执行强制归 Harness、行为指导/能力声明归 Skill、外部集成交 MCP/Tool"的责任分配答案。**本项目不要再去搭一个新的规范架构或重新定义 Skill/Harness**——应把这些作为已知的参照坐标系（ground-truth harness 职责模型），而不是作为自己的贡献。

2. **Skill↔Harness 能力迁移的可行性与收益已被证明**：SIGIL（编译路线）、Formal Skill（runtime 对象路线）、Skill VM（编译+JIT 路线）都已演示并量化了把过程协调、环境诊断、重复代码生成等从模型/skill 侧迁到确定性运行时代码的收益（遵循度↑、token↓）。**本项目不应再做"证明能力可以迁移"的系统构建或 benchmark**——这会与这三篇直接重叠。

3. **确定性 vs 模型判断的划分已经成熟**：6/7 篇显式处理此轴（B.2）。**本项目不应把"区分确定性代码与模型判断"当作新颖发现**，而应直接沿用。

4. **GitHub skill 的大规模演化图景已有基线**：How Agent Skills Evolve 已给出 84,200 skill / 750,898 commit 的组件组成、变更模式、动机与 project-coupled / redundancy / reliability 缺失等基线事实。**本项目不应重复做"skill 里有什么组件、怎么演化"的统计**——而应在其分类法与数据之上，引入新的分析视角（职责混合、与 harness 对照）。

5. **Skill 效果的跨 harness 评测已有基准**：SkillsBench（87 任务×18 配置）已证明 harness 中介 skill 收益。**本项目不应再建一个 skill 效果 benchmark**。

### C.2 明确的研究空白：本项目**可以研究**什么

**核心空白：现有工作要么从 Harness 一侧描述"原生该有什么"（Harness Engineering、Harnessing Agent Skills），要么从系统一侧演示"把什么迁过去更好"（SIGIL、Formal Skill、SkVM），要么从 skill 一侧统计"里面有什么、怎么变"（How Agent Skills Evolve）——但没有任何工作把真实仓库中成千上万的 Skill 拿出来，对照一个 Harness 原生职责模型，经验性地测量：(a) Skill 中实际封装了哪些本属运行时的职责，(b) 单个 Skill 内部任务流程与运行时职责的混合程度，(c) Skill 内容与真实 Harness 已原生提供的职责之间的重叠，以及 (d) 通用能力与项目专属配置在 Skill 中的混合。**

具体可研究的经验问题（对应本项目两个 RQ 的可操作化）：

- **RQ1（Skill 封装了哪些能力与职责）的空白延展**：How Agent Skills Evolve 给出了组件出现率，但把 Verification/Recovery 折叠在 Workflow 下，且不把它们框定为"运行时职责"。**本项目可做而前人未做的**：在 GitSkills 上系统标注 Harness-oriented 职责（Tool Dispatch、State/Checkpoint、Recovery、Permission、Trace、Context/Memory、Completion Verification）在 skill 正文/附属脚本中的出现比例与共现模式，区分"仅提及 / 要求 Agent 执行 / 提供脚本实现 / 要求运行时保证不变量"四个等级——这是把 B.3 表中"落点分歧"落到真实数据上的第一次测量。

- **RQ2（Skill 职责与 Harness 原生职责的重叠）的全新空白**：没有任何工作建立过 skill 内容 vs. harness 原生职责的对照。Harness Engineering 的七子系统 + Harnessing Agent Skills 的四层 RA 提供了 harness 侧清单，但从未被用来扫描真实 skill、量化重叠。**本项目可做**：选取 2–3 个公开 harness（任务 4）的原生职责作为 ground-truth，与 GitSkills 中 skill 的职责标注对照，区分**真正重复**（同一职责两边都实现）、**上下游依赖**（skill 声明、harness 强制执行，如 Harnessing Agent Skills Sec 4.2 的合法模式）、**互补**（skill 补 harness 缺的领域流程）三种关系，并给出重叠比例。这直接回答"能力放错层导致了多少重复"——这是全部 7 篇都没有的经验证据。

- **跨仓库复用中的职责漂移**：SkVM 与 How Agent Skills Evolve 都触及跨仓库复用（SkVM 的 capability profile、Evolve 的 redundancy），但都没区分"精确内容重复"与"语义相似"，也没研究同一 skill 内容在不同仓库中是否被附加了不同的项目专属配置或运行时职责。**本项目可做**：用 GitSkills 的精确 content hash（任务 2 已验证字段存在）统计 skill 跨仓库出现情况，再抽样做语义相似度，观察职责是否随复用漂移。

### C.3 效度提醒与边界

- **不是空白的部分必须明确让位**：论文 Related Work 中要把 Harnessing Agent Skills（规范框架）、SIGIL/Formal Skill/SkVM（迁移实现）、How Agent Skills Evolve（经验基线）放在前面，明确说本研究**不重复**它们的贡献，而是在它们之间架起一座经验桥梁——**用真实 skill 数据测量规范框架中假设的边界在实践中是否被遵守、被违反到什么程度**。这个定位既避免了伪空白，又凸显了新颖性。
- **结论的适用边界**：任务 4 的 harness 对照结论仅适用于所选 2–3 个系统，不能推广到整个生态；本研究的经验发现也限于 GitSkills（公共 GitHub SKILL.md），不覆盖私有/企业 skill（How Agent Skills Evolve 自承同样局限）。这些应写入效度威胁。


