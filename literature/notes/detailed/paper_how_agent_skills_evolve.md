# 论文精读提取：How Agent Skills Evolve: A Large-Scale Empirical Study of Skills on GitHub

> 证据来源：arXiv:2611.04456v1 [cs.SE] 03 Nov 2026，HTML/PDF 全文（12 页）。所有引语保留英文原文，附节/表/图位置。

---

## 元信息

### M1 标题、作者、venue/年份、链接
- 标题：**How Agent Skills Evolve: A Large-Scale Empirical Study of Skills on GitHub**
- 作者：Jinjun Huang, Jialun Cao, Junxiao Han, Zhonghao Jiang, Shing-Chi Cheung, Zhongxin Liu（†Zhejiang University；‡HKUST；§Hangzhou City University）
- 发表：arXiv 预印本，2026-11-03（v1），分类 cs.SE
- 链接：`https://arxiv.org/abs/2611.04456`；HTML：`https://arxiv.org/html/2611.04456`
- 数据/代码：`https://github.com/ZJU-CTAG/SkillEMP`（Sec VIII DATA AVAILABILITY）

### M2 论文类型
**大规模实证研究（Large-Scale Empirical Study）**。在 GitHub 上挖掘 skill 制品及其提交历史，构建组件/变更模式/动机的分类法，用 LLM 辅助大规模标注，做统计分析。不提出新系统/架构，也不做形式化或基准评测。

---

## 核心内容

### C1 研究问题（原文表述）
论文研究 skill 的**演化（evolution）**，而非能力归属。四个 RQ（Sec I）：
- **RQ1**："What is the current status of agent skills in open-source repositories?"（composition + evolution frequency）
  - RQ1.1："What are the main components of agent skills?"
  - RQ1.2："How frequently do agent skills evolve over time?"
- **RQ2**："Which components of agent skills are modified during evolution?"
- **RQ3**："What types of changes characterize agent skill evolution?"
- **RQ4**："What motivates the evolution of agent skills?"

总问题表述（Sec I）："we aim to learn how frequently they evolve, which parts are modified, what kinds of changes developers make, and what motivations drive these changes."

### C2 核心方法 / 技术路线（简明）
1. **数据集构建**（Sec III-A）：采集窗口 2025-09-01 至 2026-04-23；用 GH Archive 筛 >3 stars 且 >3 push events 的仓库（196,970 个）；pattern-based 搜索 `skill.md`、`.codex/skills`、`.claude/skills`、`skills/` 下的 markdown（296,051 候选）；要求有非空 name/description、>100 bytes；要求每个 skill >3 个 commit 并做 diff 校验去非实质提交 → 最终 **84,200 skills / 7,776 repos / 750,898 commits**。
2. **组件分类法**（Table I，Sec III-B）：人工标注 383 个 skill 文件（95% 置信 ±5%），得到 5 个顶层组件：**Metadata / Workflow / Knowledge / Resources / Others**；Workflow 下细分 **Execution / Verification / Recovery / Format specification**。
3. **变更组件识别**（Sec III-C）：对主动演化的 skill 取前后版本，按 Markdown block 解析 SKILL.md，用 **DeepSeek-V4-Flash** 给每个 block 打组件标签，再把 commit diff 的行映射到 block → 定位被修改的组件。辅助资源文件只做 file-level diff。
4. **变更模式与动机分类法**（Sec III-D）：人工抽样 404 commits/27 skills，构建二维分类法——**how**（变更操作）与 **why**（动机），动机顶层沿用软件维护分类：**Corrective / Adaptive / Perfective / Preventive**；再用 LLM 大规模自动标注（component/change-pattern/motivation 准确率 0.881/0.816/0.840，Table IV）。
5. RQ2–RQ4 进一步只在 **>40 stars 且 skill 文件 >10 commits** 的子集（5,628 skills）上做组件级分析。

### C3 主要发现 / 结论（原文要点 + 位置）

**数据集规模**："capturing 84,200 skills and 750,898 related commits from GitHub"（Abstract）。

**Findings 1**（Sec IV-A1）："Skills are currently used primarily to structure prompts, procedural guidance, and domain knowledge. At the fine-grained level, they provide limited explicit quality assurance and failure-handling mechanisms. 36.4% of skills are incomplete in the metadata component."
- 具体数据（Sec IV-A1 / Fig 5）："only 35.2% of skills include verification steps, and only 49.6% include recovery instructions for handling failures. This indicates that existing skills often lack support for reliable execution."；顶层组件 metadata/workflow/knowledge 出现率 99.9%/98.2%/97.8%，而 code scripts 仅 14.6%（Fig 4）。

**Findings 2**（Sec IV-A2 / Fig 6）："58.5% of skills experience limited maintenance, and frequent evolution is concentrated in a small subset of complex and project-coupled skills … Skill evolution is also temporally concentrated, with most changes occurring within short-term windows."
- 具体："58.5% of skills undergo fewer than five evolution events and 4% … more than 20"；"86.9% of them [frequently evolved skills] are packages that include auxiliary documents, scripts, or project-specific resources"；"83.1% of consecutive evolution events occur within one week"。

**Findings 3**（Sec IV-B / Fig 7）："Among actively evolved skills, skill evolution is concentrated in instruction-oriented components." Workflow/knowledge/metadata 合计占 86.0% 的组件级变更；workflow 占 40.0%。

**Findings 4**（Sec IV-B）："Fine-grained skill evolution mainly targets execution-oriented content, while reliability-oriented components often receive less attention from developers."
- 具体：workflow execution 18.6%、knowledge internal guidance 14.7% 最高频；"verification (4.7%) and recovery (7.1%) are modified less frequently"。

**Findings 5**（Sec IV-C / Table II）："Change patterns are dominated by incremental enrichment and refinement, while structural reorganization is rare." Knowledge Enrichment 9.00%、Workflow Refinement 8.50% 等前五占 38.57%；结构性变更（Knowledge Restructuring 1.74%、Workflow Integration 0.07%、Artifact Refactoring 0.63%）合计仅 2.44%。

**Findings 6**（Sec IV-C）："Redundancy is a practical maintenance issue in skill evolution. Developers can simplify skills by removing unnecessary artifacts, reducing duplicated instructions, and streamlining workflows."
- 具体：Unnecessary Artifact Cleanup 3.99% + Expression Simplification 3.63% + Duplication Reduction 3.44% + Workflow Simplification 2.07% = 13.13%；动机是 "context-length pressure"。

**Findings 7**（Sec IV-D / Fig 8）："Skill evolution is dominated by Perfective maintenance"（50.37%）；fine-grained 前三位 Completeness Improvement 15.61%、Knowledge Improvement 9.76%、Retrieval Improvement 9.38%。"reliability- and risk-oriented maintenance receive limited attention."

**Findings 8**（Sec IV-D / Table III）："Security-related skill changes rarely translate into observable scanner-confirmed risk reduction." 用 Cisco / Snyk 扫描器，876 个 Security Enhancement 提交中风险下降的仅 13.01%（Cisco 15.2% / Snyk 10.8%），多数不变甚至上升。

**五条 key implications**（Abstract，对应 Sec V-B Research Opportunities）：
> (i) "reliability receives less attention in skill composition and change, motivating **execution-contract skill design that incorporates verification and recovery mechanisms**";
> (ii) "evolution changes concentrate in **project-coupled skills**, calling for automated just-in-time skill updating mechanisms";
> (iii) "change patterns are dominated by incremental enrichment and refinement, motivating pattern-guided skill enhancers";
> (iv) "**redundancy** is a practical maintenance issue, highlighting the need for context-efficient skill representation";
> (v) "security-motivated changes show limited risk reduction, suggesting skill regression testing methods."

---

## 职责定义与边界（本研究最关心）

### D1 该论文如何定义 Skill？把哪些职责归给 Skill？
定义（Sec II-A）：
> "An agent skill is a predefined, reusable, task-oriented capability module that helps agents solve specific tasks. Unlike knowledge encoded in model parameters, **skills are external artifacts that explicitly describe task-specific workflows, tool usage patterns, constraints, and domain expertise**."

Sec I：
> "A skill is a structured, reusable functional unit that can be loaded into the agent context as needed … organized around a main instruction file (e.g., SKILL.md), which contains metadata for retrieval, workflow instructions, and task-specific knowledge, and may be accompanied by executable scripts and associated resources."

**归给 Skill 的职责**由其组件分类法（Table I）明确给出：
- **Metadata**：Identity / Functionality / Trigger condition（检索与调用条件）
- **Workflow**：Execution（步骤/操作逻辑）/ **Verification**（"Steps for validating intermediate or final results during the workflow"）/ **Recovery**（"Error-handling or fallback strategies for failed executions"）/ Format specification
- **Knowledge**：Internal guidance / Complementary documents
- **Resources**：Code scripts / Data files
- **Others**

> 关键：论文把 **Verification 与 Recovery** 显式列为 Skill 的 Workflow 子组件——即把"结果验证/失败恢复"这类运行时职责归入 Skill 侧（作为自然语言指令），并观察到它们代表性不足（35.2% / 49.6%，变更占比 4.7% / 7.1%）。

### D2 该论文如何定义 Harness（runtime / execution environment / agent loop）？把哪些职责归给 Harness？
**未定义 / 未讨论。** 全文没有出现 "harness" 作为一个承担职责的实体（仅参考文献 [32] 标题 "SkillHone: A harness for continual agent skill evolution" 被引用，但论文自身不分析 harness）。

"execution environment" 仅作为 skill 适配的外部上下文出现，而非职责归属方：
- Sec IV-A1："many skills do not package custom executable logic, and may instead rely more heavily on natural-language instructions, **the agent's general reasoning capabilities, and tools available in the execution environment**."
- Sec III-D（Adaptive）："the surrounding toolchain, execution environment, interface, data format, or target task evolves."

即：论文不建模 "harness 原生职责"，也不划分哪些职责属于运行时/agent loop。→ **D2 = 未提及（无 harness 概念与职责划分）**。

### D3 Skill 与 Harness 之间的交互方式（发现/加载/激活/编译/派发/hook）？
**未讨论机制细节。** 仅在概念层面提到检索与加载：
- Sec I："By retrieving and composing skills during execution, agents can acquire domain-specific capabilities"
- Trigger condition（Table I）："Conditions that determine when the skill should be retrieved or invoked"

没有描述 harness 侧的发现/加载/编译/派发/hook 注入机制，也不分析 skill 与 runtime 的实际交互。→ **D3 = 仅高层提及 retrieval/trigger，无具体机制**。

### D4 执行主体：LLM 判断 vs 确定性代码 vs 外部 Tool？是否显式区分？
**未显式建立执行主体框架。** 仅隐式对比：
- Sec IV-A1：code scripts 仅出现在 14.6% 的 skill 中，"many skills do not package custom executable logic, and may instead rely more heavily on **natural-language instructions, the agent's general reasoning capabilities, and tools available in the execution environment**."
- RQ3 例子（Sec IV-D）："`0xBigBoss/skills/tilt` added a 'Verifying Updates Applied' workflow with shell commands to check resource status"——这里验证逻辑既可以是 NL 指令也可以是 shell 脚本，但论文不按执行主体分类。

→ **D4 = 部分隐式区分（NL 指令 vs 脚本 vs agent 推理 vs 工具），但无显式执行主体分类，也不据此讨论归属。**

---

## 运行时控制机制（R1）

逐项标注：①仅提及 ②要求 Agent 执行 ③提供实际脚本/代码实现 ④要求运行时保证某执行不变量。

| 机制 | 落在 Skill 侧 / Harness 侧 | 证据与级别 |
|---|---|---|
| Tool Dispatch / 工具调用编排 | Skill 侧（作为 workflow 里的 "tool usage patterns" 指令） | ② 提及为 skill 描述内容，无 harness 侧派发建模。Sec II-A: "tool usage patterns" |
| State / Checkpoint | 未提及 | 无 |
| Recovery / 重试与错误恢复 | **Skill 侧**（Workflow→Recovery 子组件） | ①② 定义为 skill 组件（Table I: "Error-handling or fallback strategies for failed executions"）；仅 49.6% skill 含之、变更占 7.1%（Sec IV-A1/B）；无 harness 保证。Sec V-B 建议把 recovery 写进 skill（"execution-contract skill design"） |
| Permission / Sandbox | 未作为运行时机制讨论 | 仅 RQ4 用扫描器测 skill 文本的安全风险（Sec IV-D），不涉及权限/沙箱的归属 |
| Trace / Observability | Skill 侧（元数据可追溯性） | ① "Traceable Metadata Change" 是变更模式（Table II, 7.59%）；Sec V-C 要求 skill "traceable across their evolution history"——指制品演化可追溯，非运行时 trace |
| Context / Memory | 运行时上下文（不属于 skill 组件） | ① Sec V-B: "every loaded skill competes with task history, observations, tool outputs, and retrieved documents for a limited agent context"；R3 讨论因上下文压力做冗余删减（Sec IV-C）。Memory 不是 skill 组件 |
| Completion Verification | **Skill 侧**（Workflow→Verification 子组件） | ①② 定义为 skill 组件（Table I: "Steps for validating intermediate or final results during the workflow"）；仅 35.2% skill 含之、变更占 4.7%（Sec IV-A1/B）；无 harness 侧不变量保证。Sec V-B 建议在 skill 内加 "validation criteria" |

> 小结（对本研究关键）：该论文把 **Verification 与 Recovery 这两项运行时职责明确定位在 Skill 内**（作为 workflow 子组件），并因发现其缺失/少被修改，主张**把它们"写进 skill"**（execution-contract skill design），而**没有**考虑把它们上移到 harness 作为运行时保证。它不提供任何运行时不变量（级别 ④）。

---

## Capability Placement（重点核查）

### P1 是否显式讨论"某项能力应该放在哪里"（Harness-native / Skill-native / Tool / Project Configuration 的归属选择）？
**否——未讨论 placement 权衡。** 论文不提供 "某能力该放 skill 还是 harness" 的决策框架。

最接近的表述是 Abstract / Sec V-B 的 implication (i)，但它是**单向处方**（把验证/恢复加进 skill），而非比较选项：
> Sec V-B："Future work could move beyond instruction-only skill design and **define execution-contract schemas that include expected outputs, validation criteria, and recovery actions**."

这隐含地把 verification/recovery 划归 skill，但没有论证为何不放 harness，也没有与 tool/project-config 对比。→ **P1 = 否**。

### P2 是否讨论 Skill 与 Harness 之间的能力迁移 / 职责重分配？
**否——未讨论。** 论文研究的是 skill 制品自身随时间的演化（intra-skill change），完全不涉及 "把 prompt 里的流程编译进 harness" 或反向的职责迁移。无 skill↔harness 边界重划的内容。→ **P2 = 否，明确未讨论（研究的是演化而非 placement / migration）**。

### P3 三对边界划分
- **确定性机制 vs 模型判断**：**未讨论**。仅隐式提到 code scripts（14.6%）vs NL 指令，但不以此为分析轴，也不讨论二者在 skill/harness 间的归属。
- **运行时职责 vs 任务流程**：**未区分——且其分类法将二者折叠**。Verification、Recovery 被归入 **Workflow**（任务流程）组件之下（Table I），即论文把运行时性质的职责（验证/恢复）当作任务流程的子项处理，没有把"运行时职责"单独切出。这恰恰说明现有工作不区分这一边界（正是我们要挖掘的空白）。
- **通用能力 vs 项目专属能力**：**有讨论，核心轴之一是 "project-coupled skills"**。
  - Findings 2 / Sec IV-A2："frequent evolution is concentrated in a small subset of complex and **project-coupled skills**"；"86.9% of them are packages that include auxiliary documents, scripts, or **project-specific resources**."
  - Sec V-B（Research Opportunity）："Automating just-in-time skill updating … frequent skill evolution is concentrated in a small subset of complex and project-coupled skills. As these skills are closely tied to project-specific contexts, they must be continuously updated."
  - 即论文识别出"项目耦合/项目专属 skill"这一类，但它是从**演化频率**角度切入，未讨论"项目专属能力是否应放 project configuration 而非 skill"。→ **P3 第三对 = 部分讨论（识别 project-coupled 现象，未讨论其能力归属选项）**。

---

## 局限与未解决问题

### L1 论文明确承认的局限（Sec VI Threats to Validity + 方法自陈）
1. **内部效度——依赖模型标注**（Sec VI Internal Validity）："Our component-level analysis relies on model-based identification of components and their subsequent 'how'/'why' annotations." 缓解：人工建分类法 + 结构化 prompt + 与人工标注交叉验证，准确率 0.913 / 0.816 / 0.840。
2. **外部效度——仅公共 GitHub**（Sec VI External Validity）："Our dataset is collected from public GitHub repositories, and the findings may not fully generalize to private skills or enterprise settings."
3. **RQ2–RQ4 样本偏向活跃/高可见 skill**（Sec VI + Sec IV-B）："the findings of RQ2–RQ4 are based on relatively active and visible skills, and may not fully generalize to low-activity skills or skills from less visible repositories." 实际只在 >40 stars 且 >10 commits 的 5,628 个 skill 上做组件级分析。
4. **采集窗口与存活偏差**（Sec III-A）：窗口仅 2025-09-01 ~ 2026-04-23（skill 概念 2025-10 由 Anthropic 正式提出）；要求每个 skill >3 个 commit，排除了短命/未维护 skill。
5. **辅助资源文件只做 file-level diff**（Sec III-C）："For auxiliary resource files, we do not parse their internal content … we extract their file-level diffs"——脚本/配置内的运行时逻辑未做内容级分类。
6. **标注模型单一**（Sec III-C/III-D）：组件与模式/动机标注均使用单一模型 DeepSeek-V4-Flash。

### L2 从本研究（挖掘 Skill–Harness 职责边界与重叠）视角，该论文**没有做什么**（分析性判断，非原文）
1. **未测量单个 skill 内的职责混合（duty mixing）**：组件分类法只统计各组件的出现频率与变更频率，**不量化一个 skill 内部把"任务流程"与"运行时职责（verification/recovery/permission/trace）"打包在一起的程度**，也不测量 co-occurrence / 耦合。
2. **未量化 Harness-oriented 职责在 skill 中的出现比例**：它报告了 Verification（35.2%）与 Recovery（49.6%）的原始占比，但**没有把这些重新框定为"本应属于 harness 的运行时职责泄漏/缺失在 skill 中"**，也没有给出"含运行时职责的 skill 占比"这类对 placement 直接相关的度量。
3. **未做 skill 内容与真实 harness 原生职责的对照**：没有任何 ground-truth 的 harness 职责模型（如 Claude/Codex/Anthropic harness 原生提供什么），因此**无法判断 skill 里的哪些组件与 harness 原生能力重叠或冗余**。redundancy（Findings 6）只指 skill 内部/跨 skill 的文本冗余，不是 skill↔harness 重叠。
4. **未讨论能力归属的 placement 决策**（P1/P2）：把 verification/recovery 默认划归 skill（execution-contract skill design），**从未比较 harness-native、tool、project-config 等替代位置**，也没有迁移/重分配的概念。
5. **未区分确定性代码 vs 模型判断作为执行主体**（D4），因此无法分析"某职责该由确定性运行时保证还是交给模型判断"。
6. **未建模 skill↔harness 交互机制**（D2/D3）：加载/激活/派发/hook 等均无分析，边界无从谈起。
7. **演化数据仅来自 Git 提交**：未捕获非 Git 的 skill 变更、运行时动态编辑、或 harness 侧的行为；且 >3 commit 的过滤引入存活偏差。
8. **辅助文件（scripts/config）内容未分类**：脚本中的运行时逻辑（重试、检查、权限）无法进入组件统计，可能低估 skill 内运行时职责的真实比例。

---

## 与本研究的关系

### O1 重叠部分
- **同为 GitHub 大规模 skill 挖掘**：都从开源仓库采集 skill 制品并构建内容分类法；本研究的数据来源/方法与该文（及其数据集 SkillEMP）高度可比，甚至可复用其 84,200 skill / 750,898 commit 数据集作为起点。
- **都关注 skill 内含什么**：该文的组件分类法（尤其把 Verification/Recovery 归入 Workflow）为本研究识别"skill 中出现了哪些运行时职责"提供了现成标签与基线数据（35.2% 含 verification、49.6% 含 recovery）。
- **都触及 project-coupled skills**：该文确立的"项目耦合 skill 演化更频繁"现象，是本研究"通用 vs 项目专属能力归属"问题的经验起点。

### O2 最值得引用的原文引语（精确位置，用于 Related Work）
**引语 1（可靠性/验证/恢复在 skill 中缺失——支撑"运行时职责在 skill 侧缺位"的动机）**：
> "At the fine-grained level, Figure 5 shows that 92.5% of skills contain functionality descriptions, while **only 35.2% of skills include verification steps, and only 49.6% include recovery instructions** for handling failures. This indicates that existing skills often lack support for reliable execution." —— **Sec IV-A1（RQ1.1，对应 Fig 5）**；并见 Abstract implication (i)："reliability receives less attention in skill composition and change, motivating execution-contract skill design that incorporates verification and recovery mechanisms."

**引语 2（项目耦合 skill——支撑"通用 vs 项目专属"轴）**：
> "frequent evolution is concentrated in a small subset of complex and **project-coupled skills**. This concentration suggests that **project-coupled skills incur high manual maintenance costs** as their dependent projects evolve" —— **Sec I（RQ1.2 陈述）/ Findings 2（Sec IV-A2）**；数据点见 Sec IV-A2："86.9% of them [frequently evolved skills] are packages that include auxiliary documents, scripts, or project-specific resources."

（可选第三引语，用于凸显其 placement 预设）Sec V-B："many skills still describe task procedures without specifying how agents should check results or handle failures … define execution-contract schemas that include expected outputs, validation criteria, and recovery actions." —— 表明其把验证/恢复处方到 **skill 内**，可作为我们批评"现有工作默认 placement=skill、未探讨 harness 替代"的靶子。

---

## 整体定位（3-5 句）
该论文属于 **"skill 作为软件制品的经验性演化研究"** 一派，是迄今最大规模的 GitHub skill 演化实证（84,200 skills / 750,898 commits），在数据规模、组件/模式/动机三维分类法上为本领域提供了基线经验事实。它的核心贡献是刻画 **skill 内部在改什么、怎么改、为什么改**，并发现可靠性（verification/recovery）与项目耦合（project-coupled）两大痛点。对 **capability placement** 问题，它的贡献是**间接且隐性**的：它把 verification/recovery 显式列为 skill 的 workflow 子组件并默认其应留在 skill 内（execution-contract skill design），但**完全没有讨论 skill vs harness 的职责边界、能力迁移或重叠**——这正是我们的研究要填补的空白：在它的数据与分类法基础上，引入 harness 原生职责作为对照，量化单个 skill 内运行时职责与任务流程的混合、以及 skill 与 harness 的重叠。
