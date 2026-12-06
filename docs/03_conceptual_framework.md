# 03 · 概念框架（Conceptual Framework）

- 文档状态：**v1.0 · 冻结**（2026-12-06，DL-003）
- 本文件定义四类职责、六个 Harness 工程面、四级证据、四个边界张力指标。Codebook（`04`）只做操作化，不得与本文件冲突。

## 1. 三个基础定义

**Skill.** 一个目录，含 `SKILL.md`（YAML front matter + 自然语言正文），可选脚本与参考资料；模型在运行时依据 `description` 自主决定是否加载。定义取自 GitSkills 与 Anthropic 开放规范。[GitSkills]

**Harness.** 模型之外的运行时，负责把 LLM 接到世界上：执行循环、工具调用、上下文管理、安全控制、编排、扩展面。本文采用 Harness Engineering 的表述："an agent is a model plus a harness"。[HarnessEng]

**Layer（职责层）.**
> 一个能力"属于哪一层"，取决于**谁必须保证它发生**：
> 模型自觉（Skill）· 确定性执行（Tool）· 运行时强制（Harness）· 环境给定（Project）。

这个判据（enforcement locus）是整个框架的支点。它把"文档里提到了什么"与"责任落在谁身上"分开，也正是 Mention ≠ Mechanism 的根源。

## 2. 四类职责

### 2.1 `HN` — Harness-native（运行时基础设施与执行控制）

**定义**：要求运行时（而非模型的一次性发挥）保证某种执行性质：上下文预算、工具路由与权限、进程/沙箱生命周期、重试与循环、会话状态、验证门禁与可观测证据。

**包含**：上下文裁剪/预算、工具白名单与审批、沙箱与文件边界、后台进程管理、超时与重试、子代理编排、会话持久化、日志/trace、输出校验门禁。

**排除**：
- 只是"提到"某个运行时概念，但行为要求落在工具用法上 → `TL` + `MEN`；
- 只是说明项目里某个运行时已预装（`openpyxl` is preinstalled） → `PC` + `INS`（这是环境事实，不是要求运行时提供能力）。

### 2.2 `SK` — Skill-native（任务知识、领域经验、行为流程）

**定义**：可迁移的任务知识：领域判断、设计准则、启发式、质量品味、分步工作流。它的正确性依赖人类经验，不依赖某个执行器。

**包含**：设计哲学、写作准则、"先做 A 再做 B"的流程、常见陷阱与理由、验收品味。

**排除**：把流程写成可直接执行的脚本 → 该条降为 `MEC` 的 `HN`/`TL`；项目专属路径与命令 → `PC`。

### 2.3 `TL` — Tool/Action（操作接口与确定性执行单元）

**定义**：具体操作接口的确定性用法：库函数、CLI 参数、API 端点、文件格式细节、返回码语义。

**包含**：`pypdf` 的合并调用、`qpdf` 参数、`pptxgenjs` 的 `color` 必须是 6 位十六进制、`load_workbook` 两遍读法。

**排除**：描述"应该用什么工具"而不给接口细节 → `SK` + `MEN`（选型建议属于经验）。

### 2.4 `PC` — Project Context/Configuration（项目环境、约束与配置）

**定义**：只对某个项目/团队/环境成立的事实与约定：路径布局、构建命令、依赖已预装、命名规范、发布流程。

**包含**："脚本路径相对于本 skill 目录"、"npm 包已预装不要 `npm install`"、"本项目用 pnpm 而非 npm"。

**排除**：跨项目通用的工具用法 → `TL`；通用工程约束 → `SK`。

### 2.5 判定顺序（必须按序提问，避免重复计类）

```text
Q1 这条内容是否只在描述某个项目/环境的既有事实或约定？        → 是：PC
Q2 是否给出了具体接口/参数/格式的确定性用法？                  → 是：TL
Q3 是否要求"运行时"保证某种执行性质（预算/权限/生命周期/门禁）？ → 是：HN
Q4 其余（知识、判断、流程、品味）                              → SK
```

**平局规则**：若一条内容同时满足 Q2 与 Q3，看**执行落点**——由确定性代码/工具完成的记 `TL`，由运行时机制保证的记 `HN`；两者都成立的，**允许双标签**（见 §6）。

**为什么顺序是 PC→TL→HN→SK**：越靠前的类别越"局部、可验证"，越靠后的越"通用、依赖判断"。先排除局部事实，可以避免把"项目路径"误标成"工具用法"。

## 3. 六个 Harness 工程面（`HN` 子类）

`HN` 必须落到一个子类；一个 `HN` 标签只能有一个子类（多面则拆成多个标签）。

| 子类 | 工程面 | 判定问句 | 典型痕迹 |
|---|---|---|---|
| `HN-CTX` | 上下文与记忆 | 是否在管理"模型看到什么、看多少"？ | 上下文预算、禁止读大文件、摘要/检索策略 |
| `HN-EXEC` | 执行控制 | 是否在管理进程、沙箱、审批、文件边界、超时？ | 启停服务器、headless、权限、清理临时文件 |
| `HN-ORCH` | 编排与循环 | 是否在管理多步/多代理的调度、重试、终止？ | 决策树、子代理、重试、迭代上限 |
| `HN-TOOL` | 工具面 | 是否在管理工具的注册、选择、参数校验、权限？ | 工具命名规范、参数 schema、错误语义 |
| `HN-STATE` | 状态与持久化 | 是否在管理工作区/会话的持久状态？ | 中间产物目录、断点续跑、状态文件 |
| `HN-EVID` | 证据与可观测 | 是否在生成/校验"做对了"的证据？ | 校验脚本、日志、退出码契约、验收门禁 |

> 与 [HarnessEng] 的关系：该文以七个子系统解剖 11 个生产 Harness，摘要列出的规范面为 loop、tools、context management、safety controls、orchestration、extension surfaces。**本研究不照搬其分类**，而是按"谁必须保证"重新划分为上表六个工程面，以便与 Skill 文本中的行为要求直接对齐。两套分类的逐项映射由成员4 维护在 `data/interim/harness_subsystem_map.csv`，论文中只报告映射后的结果。

## 4. 四级证据（Evidence Ladder）

同一个职责，写法不同，可执行性差一个量级。**证据等级是对"这条职责是否真的被执行"的强度判断，不是对文本好坏的判断。**

| 等级 | 名称 | 操作化定义 | 判定测试 | 真实例子 |
|---|---|---|---|---|
| `MEN` | Mention | 只是提到某个机制/制品存在，既不指挥行为，也不提供可执行物 | 删掉这句，行为不变 | `mcp-builder`: "Context Management: Agents benefit from concise tool descriptions and the ability to filter/paginate results."（在讲**如何设计工具**，不是在要求 agent 管理上下文） |
| `INS` | Instruction | 用祈使/禁止句要求 agent 执行某行为，合规性依赖模型自觉 | 句子含 always/never/do not/must + 行为动词，但无配套可执行物 | `webapp-testing`: "**Always run scripts with `--help` first**… DO NOT read the source until you try running the script first… pollute your context window." |
| `MEC` | Mechanism | 提供可执行制品或确定性执行路径（脚本、带具体参数的命令、具体 API 调用序列） | 存在文件/代码块，且能独立运行或直接调用 | `webapp-testing`: "`scripts/with_server.py` - Manages server lifecycle (supports multiple servers)" + 调用示例 `python scripts/with_server.py --server "npm run dev" --port 5173 -- python your_automation.py` |
| `REQ` | Requirement | 声明一条必须恒成立的不变量，且其执行点不在模型判断之内（需运行时/工具链保证） | 违反后无法靠"再读一遍指令"发现，需要外部检查或契约 | `xlsx`: "**Zero formula errors.** Never ship while `recalc.py` reports `errors_found`" 与 "`errors_found` exits 0, so never treat a clean exit as a clean workbook."（重新定义了退出码语义：harness 的"0 = 成功"在这里不成立） |

### 4.1 定级规则

1. **取最强执行落点**：同一职责若既有 prose 要求又有脚本实现，记 `MEC`，另在 `secondary_evidence` 记 `INS`/`REQ`。
2. **Mention 不得升级**：仅出现术语（"context"、"sandbox"、"retry"）而无行为要求 → `MEN`，且**不得**因此获得 `HN` 标签（标签来自职责，不来自词汇）。
3. **REQ 的门槛**：必须是"违反后外部可检测"的不变量。`pdf` 中 "Never use Unicode subscript characters … in ReportLab PDFs" 是**工具层输出约束**（`TL` + `INS`），不是 `REQ`——因为它只约束一次生成行为，没有要求运行时维持不变式。
4. **一个标签一个子类一个等级**：禁止"`HN` + `MEC~INS`"这种含糊写法。

### 4.2 为什么必须区分 INS 与 MEC

SIGIL 在 30 个 Skill / 两代模型上测得：prose 执行平均只完成其自身 Skill 要求的 56% 步骤，编译成 harness 后为 86%，完整走完流程的概率高 2.3 倍。[SIGIL] 这说明 `INS` 与 `MEC` 之间存在**可测量的行为落差**，把两者混为一谈会让 RQ2 的结论失去意义。

## 5. 边界问题（Boundary Problems）

"边界问题"不是主观评价，而是四个**可计数**的张力指标。`tension_count ∈ [0,4]`，任一指标成立记 1，不重复计。

| ID | 名称 | 形式化 | 例子 |
|---|---|---|---|
| `BT1` | **只说不做**（assertion without mechanism） | `HN` 类职责且证据等级 = `INS`，同 Skill 内无对应 `MEC` | webapp-testing 要求"不要读源码以免污染上下文"，但没有任何上下文预算机制 |
| `BT2` | **影子实现**（shadow mechanism） | `HN` 类职责且证据等级 = `MEC`，而目标 Harness 原生 `native` 提供该能力 | webapp-testing 自带 `with_server.py` 管理进程生命周期（`HN-EXEC`） |
| `BT3` | **不可执行的不变式**（unenforceable invariant） | `REQ` 且执行点未定义/依赖外部约定，Harness 未实现该契约 | xlsx 依赖 `errors_found` 但该状态以 exit 0 返回，需人工/外层脚本另行解析 |
| `BT4` | **环境硬编码**（environment hard-coding） | `PC` 类职责含绝对路径、特定版本、"已预装"假设，且与可移植性冲突 | "`openpyxl`, `pandas`, and `markitdown` are preinstalled — do not run `pip install` first" |

> BT2 的"影子"不是贬义：当 Harness 不提供该能力时，Skill 里实现它是**合理补偿**。它是否构成问题，取决于 §RQ2 的 `native/partial/absent` 对照结果。论文必须同时报告"补偿型"与"冗余型"两个数。

## 6. 混合职责的处理

1. **允许一个 Skill 有多个职责标签**（多标签，label-level 计数）。
2. **禁止**为统计方便把混合 Skill 强行归入单一类别。
3. 需要"一个 Skill 一个主类"的场合（如分层条形图），使用**派生字段** `primary_class`，规则按序：
   - 若 `HN` 标签数 ≥ 1 且占全部标签 ≥ 50% → `HN`；
   - 否则取标签数最多的类；并列时按 `HN > SK > TL > PC` 优先（因为 RQ2 关注 HN）。
   - `primary_class` **只用于可视化**，所有统计检验都在标签级或多标签指示变量上做。
4. 论文中报告混合度：`≥2` 类、`≥3` 类的 Skill 比例。

## 7. 与已有框架的关系

| 框架 | 关注点 | 与本框架的差别 |
|---|---|---|
| Harnessing Agent Skills（四层参考架构：Supply Chain / Mediation / Execution Control / Evidence & Feedback）[HarnessingSkills] | **规范性**：应该有哪些职责层 | 我们把层当作**标注维度**，测量现实 Skill 落在哪层，而不是设计层 |
| SIGIL 的 AG-IR（model-owned cognition vs code-owned mechanism）[SIGIL] | **编译**：把 prose 分离成类型化 IR | 我们用同一哲学做**测量**：证据等级就是在测"认知 vs 机制"的分布 |
| Formal Skill（JSON metadata + action schema + hook 治理）[FormalSkill] | **运行时原语**：让 skill 变成可执行状态机 | 我们不实现运行时；`REQ` 等级用来识别"本来需要这种原语"的条款 |
| Skill VM（编译 + 运行时，118k skills）[SkillVM] | **可移植与效率** | 我们不做性能；但"write once, run everywhere"正好对应 BT4 环境硬编码问题 |

**本框架的增量**：把"层级"从设计空间变成**可标注的测量对象**，并给出证据等级与四个张力指标，使"边界问题"可计数、可复现。

## 8. 框架自身的局限（写进 Threats）

1. 四类不是互斥的物理分类，判断含语义解释；已用双人标注 + κ 控制。
2. `REQ` 的判定依赖"执行点是否存在"，需要成员4 的 Harness 源码证据；对未调查的 Harness 只能记 `unknown`，不计入 BT3。
3. 静态文本无法证明运行时真实行为（见 `07_validity_and_ethics.md`）。
4. 六个工程面是为对齐 Skill 文本而重划的，与 [HarnessEng] 的七子系统不是一一对应。
