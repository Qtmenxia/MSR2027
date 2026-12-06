# 论文精读提取：Skill VM / SkVM 与 SkillsBench

> 按 `lit_review_rubric.md` 的 M1–O2 编号逐项提取。所有引语保留英文原文并标注位置（Sec / Table / Fig）。
> 证据等级说明见各篇 M1 末尾。

---

## 论文一：Skill VM（arXiv 预印本题名 SkVM）

### 证据来源说明（重要）
- **SOSP 2026 正式版**：`Skill VM: Write Once, Run Everywhere Efficiently`，Le Chen, Erhu Feng, Yubin Xia, Haibo Chen（上海交大 IPADS），SOSP '26，pp. 482–498，2026-09-28，DOI `10.1145/3830418.3843874`，ACM **Open Access**。
- **ACM 页面可抓取内容 = 摘要 + 参考文献**（正文需 JS 渲染，WebFetch 未取到正文）。
- **全文获取途径**：同一论文的 arXiv 预印本 `SkVM: Revisiting Language VM for Skills across Heterogenous LLMs and Harnesses`（arXiv:2604.03088，HTML 全文可抓取）——**作者完全一致、摘要一致、主题一致**，为同一论文的较早版本（预印本评 8 模型 / 3 harness；SOSP 正式版摘要称扩展到 10 模型 / 4 harness）。
- 二手来源：aitntnews 报道（`https://www.aitntnews.com/newDetail.html?newId=24749`）与预印本内容一致，用于交叉验证。
- **下文正文引语均出自 arXiv:2604.03088 预印本全文**（证据等级：中-高，与 SOSP 摘要及二手报道一致）；SOSP 正式版卷期信息用于元信息引用。代码：`https://github.com/SJTU-IPADS/SkVM`。

### M1 元信息
- 标题：`Skill VM: Write Once, Run Everywhere Efficiently`（SOSP 版）/ `SkVM: Revisiting Language VM for Skills across Heterogenous LLMs and Harnesses`（arXiv 预印本）
- 作者：Le Chen, Erhu Feng, Yubin Xia, Haibo Chen（Shanghai Jiao Tong University）
- Venue / 年份：SOSP '26（ACM SIGOPS 32nd Symposium on Operating Systems Principles），2026；pp. 482–498
- 链接：DOI `https://doi.org/10.1145/3830418.3843874`；arXiv `https://arxiv.org/abs/2604.03088`（全文 HTML：`https://arxiv.org/html/2604.03088`）；代码 `https://github.com/SJTU-IPADS/SkVM`

### M2 论文类型
架构 / 系统论文（compilation + runtime system）+ 大规模实证（118,000+ skills 生态分析 + 8/10 模型 × 3/4 harness 评估）。

### C1 研究问题
- "current systems treat them as raw context, causing the same skill to behave inconsistently for different agents. This fragility undermines skill portability and execution efficiency."（Abstract）
- 根因："a fundamental mismatch between static skills and the variability of underlying models and agent harnesses. The capabilities a skill demands may not align with the capabilities of the LLM invoked at runtime."（§1 Introduction）
- 三类不匹配（§2.4）：P1 Model Mismatch、P2 Harness Mismatch、P3 Environment Mismatch。

### C2 核心方法
把 skills 视作 code、LLMs 视作异构处理器；将 skill 需求分解为 **26 种 primitive capabilities**（4 大类，各带熟练度等级 L1/L2/L3）；用 microbenchmarks 离线测量每个 model–harness pair 的能力画像（capability profile）；AOT 编译器执行三遍：(1) capability-based compilation（按差距选 compensation / substitution 变换）；(2) environment binding（提取依赖并生成幂等 env-binding 脚本）；(3) concurrency extraction（构建 workflow DAG，映射到 DLP/ILP/TLP）。运行时：按 (model, harness) 选已编译 variant，通过 progressive disclosure 加载；先跑 env-binding 脚本；JIT 优化含 adaptive recompilation（失败日志触发重编译，可回滚）与 code solidification（高频参数化模板提升为可执行函数、绕过 LLM，失败回退 LLM）；resource-aware scheduler 按 API 429 / CPU / 内存限流或挂起子代理。

### C3 主要发现 / 结论
- "SkVM-optimized skills achieve the highest scores on every model–harness combination."（§6.2）平均任务完成率 +15.3%；弱模型获益最大（BareAgent 上 Qwen3-30B 比 Skill-Creator 基线高 25%）。
- "SkVM-compiled skills reduce task completion rates on only 4.5% of tasks, compared with 15% for the original skills."；跨 harness 分差从最多 13 分缩至 ≤5 分。（§6.2）
- Token 节省最高约 40%（DS-v3.2 + BareAgent）。（§6.4）
- 并发最高 3.2× 端到端加速；code solidification 带来 19–50× 延迟下降。（§6.7 / §6.8）
- 分阶段：14 类中 11 类原 skill 比 no-skill 还差；AOT 后平均分 +88%；3 轮 JIT 后 10/14 满分。（§6.3）
- 能力画像 profiling 为一次性成本：devstral-small 7.3 min / $0.033，qwen3-30B 31.1 min / $0.079。（§6.5）

### D1 Skill 定义与归给 Skill 的职责
- "A skill is a distributable, self-contained knowledge pack that enhances an AI agent's capability on a specific class of tasks."（§2.1）
- 三层结构："(1) **metadata**—a name, description, and trigger conditions that allow the agent runtime to discover and select the skill automatically; (2) **instructions**—the main body of a skill that encodes multi-step workflows, tool references, and other task-specific guidance in natural language; and (3) **bundled resources**—scripts, references, and templates stored in companion files."（§2.1）
- "A skill may introduce knowledge the base model does not have, or **constrain the model toward a prescribed workflow** when it already has the relevant capability but would otherwise improvise."（§2.1）
- **归给 Skill 的职责**：领域流程 / 最佳实践、多步工作流、工具引用、代码模板；通过 metadata 成为可发现、可选择的单元；完全运行在 prompt 层，不改权重（"can be operated entirely at the prompt level" §2.1）。

### D2 Harness 定义与归给 Harness 的职责
- "the agent does not interact with the outside world directly. It runs inside an **agent harness**, a runtime framework that sits between the model and the operating environment."（§2.2）
- "The harness manages the LLM API connection, **registers the tools the agent can call, dispatches those calls**, and controls how much conversation history fits in the context window."（§2.2）
- 差异点："Some provide a rich set of file-system and web search tools, while others expose only basic read, write, and shell execution operations. Some can spawn independent sub-agents that work concurrently, while others only support sequential execution. These differences directly affect whether a skill's instructions can be carried out."（§2.2）
- **归给 Harness 的职责**：LLM API 连接、工具注册与派发、上下文窗口管理、子代理生成、批量工具派发（OpenCode）；SkVM 还"extend the agent harnesses with custom loading and management mechanisms that enable SkVM's optimizations"（§6.1 Methodology）。

### D3 Skill 与 Harness 的交互方式
- **安装时编译**："When a user installs a skill for the first time, SkVM compiles it against the target (model, harness, host environment) before the skill ever runs... produces one or more optimized skill variants."（§4）"Compiled variants are stored per target."（§3）
- **运行时选择 + 加载**："When a task arrives, the runtime selects the variant compiled for the current (model, harness) pair and loads it through the standard progressive disclosure mechanism."（§3 / §5.1）
- **依赖预检**："Before loading the full skill context, the runtime will first execute the env-binding script to verify whether runtime dependencies are satisfied."（§5.1）
- **并发派发**：AOT 产出 ILP 注解（parallel stage over DAG nodes）与 TLP 注解（sub-agent task block with input/output contracts），"The runtime reads these annotations and dispatches them with the corresponding harness primitive."（§4.3）；目标 harness 缺对应原语则回退顺序执行。
- **对 agent 透明**："From the agent's perspective, the complexity of multiple variants is invisible: it sees a single set of skills and loads them through the same progressive disclosure mechanism."（§5.1）

### D4 执行主体（LLM 判断 vs 确定性代码 vs 外部 Tool）
论文显式区分：
- **LLM / 模型判断**：任务推理与生成质量；且被刻意排除在 primitive capability 之外——"**Semantic independence**: a primitive capability concerns structural correctness, rather than whether the output is insightful or well-argued."（§4.1.1）
- **确定性代码**：code solidification 把模板实例化为可调用函数绕过 LLM（§5.2.2）；env-binding 脚本（§4.2）；microbenchmark 成败判定（§4.1.2）。
- **外部 Tool / Action**：由 harness 注册与派发；`tool.exec` 作为可测量 primitive capability。
- 关键引语（solidification）："Subsequent invocations bypass the LLM entirely: the runtime extracts parameters from the task context, calls the instantiated function, and returns the result. If the solidified code execution causes an agent task to fail or encounters a runtime exception, SkVM triggers a fallback mechanism that re-enables LLM-based code generation to ensure correctness."（§5.2.2）

### R1 运行时控制机制与侧归属（标注 ①仅提及 ②要求 Agent/Harness 执行 ③提供实际实现 ④要求运行时不变量）
| 机制 | 侧 | 等级 | 证据 |
|---|---|---|---|
| Tool Dispatch / 工具调用编排 | Harness | ②③ | harness "registers the tools... dispatches those calls"（§2.2）；ILP 注解由 runtime 经 harness 原语批量派发（§4.3） |
| State / Checkpoint | Runtime（轻量） | ①② | runtime 记录失败/重试日志（§5.2.1）与"effective concurrency of each skill from its previous run"作为后续 hint（§5.3）；无显式 checkpoint |
| Recovery / 重试与错误恢复 | Runtime + Harness | ③④ | adaptive recompilation 记录失败并触发重编译，变差则 rollback（"If the recompiled variant performs worse, the runtime rolls back to the previous version" §5.2.1）；solidification 失败回退 LLM（§5.2.2）；env-binding 失败回退模型并把脚本输出作为额外上下文（§4.2） |
| Permission / Sandbox | Harness | ① | SkVM 本身不做沙箱；依赖 harness（BareAgent 最简 / OpenCode / OpenClaw）；env-binding 脚本在 load 时运行假设宿主可访问 |
| Trace / Observability | Runtime | ③ | "tracks the outcome of every task"、structured failure/retry logs、model self-recovery traces（§5.2.1）；监控 LLM 调用做 code signature 匹配（§5.2.2）；监控 API 延迟 / 429 / CPU / 内存（§5.3） |
| Context / Memory | Harness | ② | harness 控制上下文窗口（§2.2）；progressive disclosure 控制 skill 注入量；无持久记忆机制 |
| Completion Verification | 外部 / 无内部不变量 | ① | SkVM **没有**内置任务 verifier；评估用"automated evaluation suite comprising static analysis and LLM-based assessment"（§6.1）；失败信号靠"agent abort, human feedback"或 agent loop 重试（§5.2.1），由 harness/外部 judge 判定 |

### P1 是否显式讨论 capability placement（能力放哪）
**部分（是）——是目前最接近 placement 的工作，但框架不完全对齐。**
- SkVM 把问题操作化为"skill 需求 vs target（model+harness）能力"的差距，而非"Harness-native / Skill-native / Tool / Project-config 四选一"。它把 harness 能力当作**外生、可画像的给定**，再去适配 skill。
- 核心引语："we decompose a skill's requirements into a set of primitive capabilities, and measure how well each model-harness pair supports them."（Abstract / §1）
- "SkVM introduces **primitive capabilities**, an abstract vocabulary for expressing what a skill requires and what a target can provide. The compiler profiles each target offline with microbenchmarks for these capabilities, compares the profiling result with the skill's capability requirements, and selects the optimization strategy based on the gap."（§4.1）
- "Just as JVM bytecodes define the basic operations a Java program requires from its runtime, primitive capabilities define the basic abilities a skill requires from its target. A primitive capability is an indivisible unit... It is defined purely from the demand side, independent of any specific model."（§4.1.1）
- 它做的 placement 决策是 *skill 侧*的：compensation（往 skill 注入示例/强化约束，降低其能力需求等级）vs substitution（换一条用不同能力的等价实现路径）（§4.1.3）。**未讨论把能力内置进 harness 或项目配置层**。

### P2 是否讨论 Skill↔Harness 能力迁移 / 职责重分配
**是——明确做了多处职责迁移。**
- 环境依赖诊断从模型运行时 → 预执行脚本："This mechanism **shifts environment dependency installation from the LLM execution phase to pre-execution preprocessing**, allowing the LLM to focus solely on skill logic."（§6.6）
- 重复代码生成从 LLM 推理 → 确定性函数：code solidification "promotes them into executable code that bypasses model inference"（§5.2.2）；"Subsequent invocations bypass the LLM entirely"（§5.2.2）。
- 能力差距处理从模型临场 improvisation → 编译期注入 skill：compensation/substitution 在 AOT 阶段完成（§4.1.3）；动机是"Leaving diagnosis to the model therefore turns every missing dependency into a repeated tax on both correctness and efficiency."（§2.4 P3）
- 并行调度从 skill 顺序散文 → runtime："the runtime coordinates with the system's available resources and tool capabilities to schedule agent execution in real time"（§1）。

### P3 三对边界划分
- **确定性机制 vs 模型判断——是，强划分。**
  - "Semantic independence: a primitive capability concerns **structural correctness**, rather than whether the output is insightful or well-argued."（§4.1.1）——结构正确性 = 可由 microbenchmark 确定性测量的能力画像；洞察/论证质量 = 留给模型。
  - Code solidification：模板经多次 code signature 一致匹配才提升为确定性函数；"If the model's output consistently diverges from the code signature, the system stays on the safe LLM path and never promotes."（§5.2.2）
  - Env binding：确定性幂等脚本；失败回退模型（§4.2）。
- **运行时职责 vs 任务流程——是。** AOT 编译期改造 skill 的任务流程以适配 target；运行时接管 variant 选择、env 脚本执行、并发派发、JIT、资源限流——"the skill runtime parses compiled skill artifacts... rather than simply passing raw text to the model... coordinates with the system's available resources and tool capabilities to schedule agent execution in real time, and ensures stable and reliable agent execution."（§1）
- **通用能力 vs 项目专属能力——部分。** Primitive capabilities 刻意通用："**Generality**: each primitive capability must be broad enough to appear across many skills, keeping the total capability set small and the compiler's workload bounded."（§4.1.1）26 个覆盖 95% 的 15,063 个 skills；skill 需求则是具体的。**未讨论项目专属 / 仓库配置层**作为 placement 第三层。

### L1 论文明确承认的局限 / 未来工作
（无独立 Limitations 节，局限在 §7 Discussion 承认）
- 编译非确定性："Unlike traditional program compilation, skill compilation takes natural language as input, which inherently introduces some non-determinism into the compilation process."（§7）——靠 rollback 缓解。
- 能力覆盖："The current catalog has 26 primitive capabilities across four categories, enough to cover the 15,063 skills we analyzed. As the skill library grows, we can adopt the iterative approach described in §4.1 to expand the primitive capabilities."（§7）
- 编译成本："AOT compilation invokes an LLM, which incurs token costs. However, since skills are executed repeatedly at runtime, the compilation overhead is amortized across multiple invocations... compiled skills can be shared across users and applications."（§7）

### L2 从本研究视角未解决的问题（分析性判断，非原文）
- SkVM 把 harness 能力当作外生画像给定，**不回答"某能力该不该内置进 harness"这一设计问题**，也不提供 harness-native / skill-native / project-config 的归属决策原则。
- capability profile 测量的是 *model–harness 联合*对每个 primitive 的支持度，**不分解能力来自模型还是 harness**，也不识别 skill 编码职责与 harness 已提供职责之间的重叠 / 重复。
- 无内部 completion-verification 不变量：失败信号依赖外部 judge / agent abort / human feedback（§5.2.1），运行时自身不保证任务完成正确性。
- 只覆盖 terminal / 容器化 skill 任务；项目专属配置层（repo-level）缺失。

### O1 与本研究（GitSkills 上挖掘 Skill–Harness 职责边界与重叠）的重叠
- 同属 Skill–Harness 边界研究。SkVM 提供：(a) 把 skill 需求分解为 26 种 primitive capabilities 的词汇表；(b) 每个 model–harness pair 的经验 capability profile；(c) 把运行时职责（环境诊断、重复代码生成、并发调度）从模型/skill 侧**迁移**到确定性运行时代码的具体机制——直接对应"能力该放哪"。
- 它也用 SkillsBench 做评估，与本文基准形成闭环。本研究可复用其 primitive-capability  taxonomy 与迁移模式（compensation/substitution、solidification、env-binding）作为最接近的 prior framing。

### O2 最值得引用的原文引语（Related Work 用）
1. **能力画像核心（placement 命门）**："To make portability actionable, we decompose a skill's requirements into a set of primitive capabilities, and measure how well each model-harness pair supports them."（Abstract；亦见 §1）
2. **确定性 vs 模型判断边界**："Semantic independence: a primitive capability concerns structural correctness, rather than whether the output is insightful or well-argued."（§4.1.1）
3. **职责迁移**："This mechanism shifts environment dependency installation from the LLM execution phase to pre-execution preprocessing, allowing the LLM to focus solely on skill logic."（§6.6）；以及 "promotes them into executable code that bypasses model inference"（§5.2.2）。

### 整体定位（3-5 句）
SkVM 属于"系统 / 编译派"：把 Skill 视为可编译的自然语言程序、LLM 视为异构处理器，是目前**最接近 capability placement 问题**的工作。它对 placement 的贡献是把"能力放哪"操作化为"skill 需求 vs model–harness 能力画像"的差距测量与编译变换，并实证地把环境诊断、重复代码生成等运行时职责从模型侧迁移到确定性代码。但其框架把 harness 能力当作外生给定，不回答"某能力是否应内置进 harness / 项目配置"这一设计问题，也不分解模型与 harness 各自的能力来源或识别两者重叠。

---

## 论文二：SkillsBench

### 证据来源说明
- **全文可得**：arXiv:2602.12670 **v4**（2026-06-14）HTML 全文 `https://arxiv.org/html/2602.12670v4`，本提取所用（证据等级：高）。
- 摘要页 `https://arxiv.org/abs/2602.12670`；官网 `https://www.skillsbench.ai/`（未额外抓取，arXiv v4 为权威来源）。
- v4 为最新版；下文引语均标注 v4 的节 / 附录位置。

### M1 元信息
- 标题：`SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks`
- 作者：Xiangyi Li, Yimin Liu, Wenbo Chen, Bingran You, ... , Dawn Song（通讯 Xiangyi Li, BenchFlow；多机构 142 贡献者参与任务构建）
- Venue / 年份：arXiv 预印本 cs.AI，arXiv:2602.12670，v4 2026-06-14（v4 时尚未标注同行评议 venue）
- 链接：`https://arxiv.org/abs/2602.12670`；HTML v4 `https://arxiv.org/html/2602.12670v4`；官网 `https://www.skillsbench.ai/`

### M2 论文类型
基准评测（benchmark）论文 + 大规模实证（87 任务 × 18 model–harness 配置 = 9,396 个结果文件；2,014,000 个 source-partitioned skills 生态快照）。

### C1 研究问题
- "no benchmark systematically asks: how much do Skills actually help, and when do they fail?"（§1）
- 现有基准"fold model, harness, and augmentation effects into one pass rate"，不回答部署问题："will adding this Skill help my agent on this task, and by how much?"（§1）

### C2 核心方法
87 任务 / 8 领域，每个任务是自包含容器化单元（human-authored instruction + Docker 环境含 `skills/` 子目录 + oracle 参考解 + deterministic pytest verifier）。配对评测：matched no-Skills vs curated-Skills 条件，跨 18 个 model–harness 配置（OpenHands、Claude Code、Gemini CLI、Codex CLI）；另设 self-generated Skills 条件。在 BenchFlow 容器化 harness 上运行（统一 Skill 注入、沙箱、轨迹日志）；任务–技能解耦防泄漏；完成验证用确定性 pytest/CTRF，**不用 LLM-as-judge**。主度量 task-macro pass rate + normalized gain g。

### C3 主要发现 / 结论
- Finding 1：curated Skills 平均 +16.6pp（33.9%→50.5%；25.5% normalized gain），配置间 +4.1 到 +25.7pp。"**Skill efficacy is therefore an empirical property of a specific agent stack rather than a universal constant.**"（§5.1.1）
- Finding 3："**Harness choice materially changes how the same model uses Skills.** ... the harness's discovery, prompting, execution, and tool-use loop mediate realized benefit."（§5.1.1）
- Finding 4："**Skill discovery is usually not the bottleneck.**"（§5.1.1）
- Self-generated Skills 在 3 个配置上均低于 no-Skills 基线（−8.1 到 −11.5pp）。（§5.1.1）
- Finding 5：领域增益从 +9.7pp（Math & OR）到 +28.8pp（Natural Science）不等。（§5.1.2）
- Finding 6：≤3 模块的 focused skills 优于详尽 bundles；带 Skills 的小模型可超过不带 Skills 的更大模型。（§5.1.3）
- 13/87 任务 Skills 反而有害；根因："**a single 'correct' pipeline without applicability boundaries or lightweight fallbacks**"（§5.1.3）→ 提议给 SKILL.md frontmatter 加 "complexity contract"（expected cost、applicability boundaries、lightweight fallback path）（§6）。

### D1 Skill 定义与归给 Skill 的职责
- "we define a Skill as a reusable, file-system-based procedural package for a class of agent tasks. Each Skill contains a required **SKILL.md** file with natural-language instructions and may optionally include auxiliary resources such as scripts, templates, reference files, or worked examples."（§2 Skill Definition）
- "structured packages of instructions, code templates, resources, and reference material that augment agents at inference time without modifying model weights. Skills encode standard operating procedures, domain conventions, and task heuristics as modular artifacts mediated by the agent harness."（§1）
- Appendix M.1 四条操作性标准：**Procedural content**（how-to / SOP，非事实检索）、**Task-class applicability**（面向一类问题而非单实例）、**Structured components**（SKILL.md + 可选资源）、**Portability**（文件系统内容，"easy to edit, version, share, and use across Skills-compatible agent harnesses"）。
- 边界限定："Skills as expertise, not answers. SkillsBench requires Skills to provide domain expertise for a *class* of problems, never the solution to a specific instance."（§3）
- **归给 Skill 的职责**：how-to 流程 / SOP / 领域约定 / 代码模板 / 可执行脚本；通过 SKILL.md frontmatter（name + 一行 description）供发现；不含具体实例答案。

### D2 Harness 定义与归给 Harness 的职责
- "An agent harness is the execution layer that wraps an LLM and connects it to its environment... It **exposes tools, manages files and workspace state, executes scripts, returns observations**, and, in Skill-augmented agents, **discovers and loads relevant Skills** during inference."（§2 Agent Harness）
- "Thus, a Skill is neither model weights nor an executable tool by itself; it becomes actionable through a compatible harness that injects its instructions and exposes its resources."（§2）
- "Skills efficacy depends not only on Skills quality but also on harness implementation. Some harnesses reliably retrieve and use Skills, while others acknowledge Skills content but proceed without invoking it."（§6）
- BenchFlow 额外提供："uniform Skill injection, **sandboxing, and trajectory logging**"（§4）。
- **归给 Harness 的职责**：工具暴露、文件/工作区状态、脚本执行、observation 返回、Skill 发现/加载、执行与工具使用循环、沙箱化、轨迹日志、（任务包中的）确定性 verifier 运行。

### D3 Skill 与 Harness 的交互方式
- **发现 / 激活**："agents discover and activate Skills through the standard **progressive-disclosure mechanism**"（§3）。SKILL.md frontmatter 的 name + 一行 description "used by agents for skill discovery"（Appendix D.5）。
- **加载**：BenchFlow "hands the agent the task instruction (and Skills under the relevant condition)"（§4）；curated 条件挂载 `environment/skills/`。
- **不指定 skill**："task instructions never name which Skills to use"（§3）；"Task instructions must not reference which Skills to use, requiring agents to discover and apply relevant Skills autonomously."（Appendix M.4）
- **无编译 / 无 hook 注入**：Skill 以文件目录形式挂载，由 harness 在推理时发现加载；Skill 结构为 `skill-name/` 下 `SKILL.md` + 可选 `scripts/`、`references/`（Appendix D.5）。

### D4 执行主体
论文是基准，不系统划分执行主体，但隐含清晰分工：模型负责推理 / 工具调用 / 生成；harness 负责工具 dispatch、脚本执行、Skill 加载；完成验证是独立的确定性程序（pytest），**既不在模型也不在 skill**。明确排除 LLM-as-judge："verifiable by deterministic pass/fail tests rather than LLM-as-a-judge"（§3）。

### R1 运行时控制机制与侧归属（标注 ①仅提及 ②要求执行 ③提供实际实现 ④要求运行时不变量）
| 机制 | 侧 | 等级 | 证据 |
|---|---|---|---|
| Tool Dispatch | Harness | ② | harness "exposes tools... executes scripts"（§2）；基准不实现，由被评估 harness 提供 |
| State / Checkpoint | Harness / BenchFlow | ② | "manages files and workspace state"（§2）；每个 (config, task, condition) 建 fresh pinned container（§4）→ 干净初始状态 |
| Recovery / 重试 | 评估层（留给 agent/harness） | ① | 基准不规定恢复机制；"Unscored, stale, or rate-limited trajectories are treated as incomplete coverage for rerun/audit; timeout rows ... scored as failures"（§4） |
| Permission / Sandbox | Harness / BenchFlow + 任务配置 | ②③ | "Containerization provides isolated dependencies and clean file-system state"（App M.2）；"sandboxing"（§4）；任务标准显式 network policy：`network_mode ∈ {no-network, public, allowlist}`（App C.3） |
| Trace / Observability | Harness / BenchFlow | ③ | "trajectory logging"（§4）；公开 trajectories/results（§1） |
| Context / Memory | Harness | ①② | 由 agent loop / harness 控制上下文；无指定记忆机制 |
| Completion Verification | **Harness / 任务包侧（不在 Skill）** | ③④ | 任务含 on-disk `verifier/` 目录（App M.2）；"The deterministic test-script verifier then emits a pass/fail result"（§4）；"every task's test.sh writes its reward to /logs/verifier/reward.txt"（App B.3）；"test-script is the only strategy the 87 tasks use, which keeps the measurement free of LLM-as-a-judge variance"（App C.4）——**确认 verification/recovery 不写进 skill** |

### P1 是否显式讨论 capability placement
**否。** SkillsBench 是基准，定义了 Skill 与 Harness 的操作性边界（D1/D2），但没有讨论"某项能力该放在哪里"。它观察到 harness 中介了 skill 收益（Finding 3、§6 "Harnesses mediate Skills use"），并提议给 SKILL.md 增加 complexity contract 元数据（§6），但这是对 skill 内容的建议，不是 placement 决策框架。

### P2 是否讨论 Skill↔Harness 能力迁移 / 职责重分配
**否。** 论文预设并固定了一个分工：Skill = 文件化流程知识；Harness = 执行 / 加载 / 验证。未讨论在两者间迁移或重分配职责。

### P3 三对边界划分
- **确定性 vs 模型判断——是（仅针对 verifier，作为基准设计选择）。** "verifiable by deterministic pass/fail tests rather than LLM-as-a-judge"（§3）；"test-script is the only strategy the 87 tasks use, which keeps the measurement free of LLM-as-a-judge variance"（App C.4）。这是把完成验证明确置于确定性程序侧、排除模型判断的设计选择，但**未上升为通用 placement 原则**。
- **运行时职责 vs 任务流程——隐含。** Skill = 任务流程 / procedural guidance；Harness = 运行时（发现、加载、工具、执行、验证）；verifier 在 harness/任务包侧不在 skill。但未明确论证为原则。
- **通用 vs 项目专属——部分。** 要求 skill 面向 task class 而非单实例（App M.1 "Task-class applicability"；M.4 "Skill generality"）；**未讨论项目专属配置层**。

### L1 论文明确承认的局限 / 未来工作（§6.1 Limitations and Future Work）
- 覆盖与泛化："SkillsBench focuses on **terminal-based, containerized tasks** for reproducible evaluation, so results may not transfer directly to GUI agents, multi-agent coordination, or very long-horizon workflows." 未来扩展 multi-modal Skills / GUI vision-language agents。（§6.1）
- 因果归因与控制："Skills injection increases context length, so observed gains could partly reflect 'more context' rather than procedural structure." 需更强的 length-matched baselines（random/irrelevant text、retrieval-only 文档）以分离哪些组件（steps/examples/code resources）驱动提升，并研究自动 skill 合成。（§6.1）
- 确定性、污染与生态效度："Containerization provides state isolation but not perfect determinism or immunity to training-set leakage." 未来评估 lower-quality / auto-selected skills，研究 **Skills composition**（多 skill 何时互助或干扰，能否从原子效应预测组合性能）。（§6.1）

### L2 从本研究视角未解决的问题（分析性判断，非原文）
- 作为基准**不研究 capability placement**：不回答能力该放 skill 还是 harness，也不研究两者职责重叠或迁移。
- 它把 verifier 固定在 harness/任务包侧、skill 固定为流程知识——这个分工是**预设而非论证**的；其经验发现（harness 中介收益、skill 太重或缺 fallback 会反噬、verifier 必须确定性）为 placement 研究提供了经验锚点，但不提供 placement 理论。
- 仅覆盖 terminal / 容器化任务；GUI / 多智能体 / 长程 / 项目级配置未覆盖（论文自己也承认，见 L1）。

### O1 与本研究的重叠
- 共享 Skill–Harness 边界的操作性定义（Skill = 文件化流程包；Harness = 执行层，含发现/加载/工具/验证）。
- 其经验发现直接支撑本研究前提：harness 选择显著改变 skill 效果（Finding 3）；缺 fallback / 过重的 skill 会反噬（§5.1.3 / §6）；verifier 必须确定性且位于 harness 侧（§3 / App C.4）。
- 它也是 SkVM 的评估基准之一，两篇在此交汇。

### O2 最值得引用的原文引语（Related Work 用）
1. **Harness 中介 Skill 收益（支撑"边界重要"）**："Skills are therefore not merely extra context: the harness's discovery, prompting, execution, and tool-use loop mediate realized benefit."（§5.1.1, Finding 3）
2. **确定性验证置于 Harness 侧（不在 Skill）**："test-script is the only strategy the 87 tasks use, which keeps the measurement free of LLM-as-a-judge variance"（Appendix C.4）；或 "Each task is a containerized unit with fixed data, an oracle solution, and a deterministic verifier"（§3）。
3. **Skill 反噬的根因（暗示需 fallback / placement 边界）**："The common cause is a single 'correct' pipeline without applicability boundaries or lightweight fallbacks."（§5.1.3）

### 整体定位（3-5 句）
SkillsBench 属于"基准评测派"，本身不研究 capability placement，而是把 Skill 当作一等评测工件，用配对实验量化 skill 在不同 model–harness 栈上的收益。它对 placement 问题的贡献是间接但关键的：(1) 给出 Skill / Harness 的操作性边界定义；(2) 用 18 个配置的实证证明 harness 是决定 skill 收益的关键中介变量（Finding 3）；(3) 把完成验证明确放在 harness 侧的确定性程序中（不在 skill 内），并发现缺 fallback / 过重的 skill 会反噬——为"能力该放哪"的研究提供了经验锚点，但它本身不回答 placement 问题。

---

## 跨篇对照（P1/P2/P3 速览）

| 维度 | Skill VM (SkVM) | SkillsBench |
|---|---|---|
| P1 显式讨论 placement | **部分是**——primitive capability 词汇 + model–harness capability profile，但把 harness 能力当外生给定，仅做 skill 侧 compensation/substitution | **否**——基准，预设分工不论证 |
| P2 能力迁移 / 职责重分配 | **是**——env 诊断、重复代码生成、并发调度从模型/skill 迁到确定性运行时 | **否**——固定分工 |
| P3 确定性 vs 模型判断 | **强**——结构正确性（可测）vs 洞察质量（模型）；solidification 安全门 | **是（仅 verifier 设计）**——确定性 test-script 排除 LLM-judge |
| P3 运行时 vs 任务流程 | **是**——AOT 改流程 / runtime 管执行 | **隐含**——skill=流程 / harness=执行 |
| P3 通用 vs 项目专属 | **部分**——通用 26 primitives vs 具体 skill 需求；无项目配置层 | **部分**——task-class 通用性；无项目配置层 |
