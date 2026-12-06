# 04 · 标注规范（Annotation Codebook）

- 版本：**v1.0**（2026-12-06，Codebook 初版；先导 40 条后升 v1.1 → 冻结）
- 适用：`docs/03_conceptual_framework.md` 的操作化实现
- 标注者：成员3（全量）、成员4（先导 100% + 主样本 20%）、成员1（裁决）
- 状态：**先导样本即可用**；v1.1 冻结后，修改必须走 §9 版本流程

> 本 Codebook 的所有例子都来自 `data/raw/pilot/anthropics_skills/` 中的真实 Skill 文件（2026-12-06 抓取，来源见 `data/raw/pilot/SOURCES.csv`）。
> 引用行号对应该目录下的文件，例如 `webapp-testing.SKILL.md#L14`。

---

## 0. 标注单位与顺序

**单位**：一条唯一 Skill 内容（`file_sha` 去重后的 representative）。

**固定顺序**（不得颠倒，否则会产生"先看代码后找职责"的确认偏差）：

1. 只读 front matter（`name`、`description`）→ 记 `description_quality`（D0–D3）。
2. 读正文（`SKILL.md` body）→ 逐条抽**职责陈述**（responsibility statement），写入 long 表。
3. **最后**看 `artifact_siblings`（脚本/参考文件）→ 为每条职责定证据等级；必要时新增 `MEC` 标签。
4. 汇总单元级维度（粒度、范围、实现形式、张力）。

**时间预算**：普通 Skill 3–5 分钟；>20 KB 的 Skill 8–12 分钟。超过 15 分钟仍无法判定 → 记 `undetermined`，不要硬猜。

**每条职责陈述必须是原文可定位的片段**，长度 ≤200 字符，禁止改写、翻译、合并两句。

---

## 1. 维度总表

| 维度 | 层级 | 取值 | 多值 | 必填 |
|---|---|---|---|---|
| `class` | 标签级 | `HN` `SK` `TL` `PC` | 是（一个标签一个类） | 是 |
| `hn_subtype` | 标签级 | `HN-CTX` `HN-EXEC` `HN-ORCH` `HN-TOOL` `HN-STATE` `HN-EVID` | 否（`class=HN` 时必填） | 条件 |
| `evidence_level` | 标签级 | `MEN` `INS` `MEC` `REQ` | 否 | 是 |
| `secondary_evidence` | 标签级 | 同上，可空 | 否 | 否 |
| `granularity` | 单元级 | `G1` `G2` `G3` `G4` | 否 | 是 |
| `scope` | 单元级 | `S1` `S2` `S3` `S4` | 否 | 是 |
| `implementation_form` | 单元级 | `F1` `F2` `F3` `F4` `F5` | 否 | 是 |
| `description_quality` | 单元级 | `D0` `D1` `D2` `D3` | 否 | 是 |
| `tension_bt1..bt4` | 单元级 | 0/1 | — | 是 |
| `undetermined` | 单元级 | 0/1 | — | 是 |
| `reason_code` | 单元级 | 见 §6 | 否 | 条件 |

---

## 2. `class`：四类职责（核心）

判定顺序 **PC → TL → HN → SK**（理由见 `03` §2.5）。一条职责只给一个 `class`；若确实跨类，拆成两条标签，或按平局规则记主类并在 `notes` 说明。

| 代码 | 名称 | 一句话判据 | 典型动词 |
|---|---|---|---|
| `HN` | Harness-native | **运行时必须保证**的执行性质 | 限制上下文、拒绝、审批、启停、重试、保活、记录、门禁 |
| `SK` | Skill-native | 依赖人类经验的任务知识/判断/流程 | 考虑、优先、避免、风格、品味、按此顺序 |
| `TL` | Tool/Action | 具体接口/参数/格式的确定性用法 | 调用、传参、设置、返回、导入 |
| `PC` | Project Context | 只对本项目/环境成立的既有事实或约定 | 已预装、本仓库、相对路径、本项目使用 |

### 2.1 易混淆对的裁决

| 情形 | 判为 | 理由 |
|---|---|---|
| "脚本路径相对于本 skill 目录" | `PC` | 描述该目录布局的事实，不是工具能力 |
| "不要 `npm install`，包已预装" | `PC` + `INS` | 环境事实 + 行为要求；**不是** `HN-EXEC`（没有要求运行时管理依赖） |
| "用 `qpdf --empty --pages a.pdf b.pdf -- out.pdf`" | `TL` + `MEC` | 确定性命令，可直接执行 |
| "先跑 `--help`，不要读源码，避免污染上下文" | `HN-CTX` + `INS` | 行为要求指向**上下文预算**，但合规靠模型自觉 |
| "`scripts/with_server.py` 管理服务器生命周期" | `HN-EXEC` + `MEC` | 进程生命周期由脚本确定性保证 |
| "上下文管理：工具描述要简洁、支持分页" | `TL` + `MEN` | 这是**设计工具**的建议，不是要求 agent 管理上下文；**不是 `HN`** |
| "切勿在 ReportLab 里用 Unicode 上下标" | `TL` + `INS` | 工具层输出约束，一次生成行为，无运行时不变式；**不是 `REQ`** |
| "设计哲学必须强调手工感" | `SK` + `INS` | 品味/风格要求 |

### 2.2 三个"看起来像 HN，其实不是"的负例（必读）

**负例 A — 术语不是职责**
> `mcp-builder.SKILL.md#L31-L32`：
> "**Context Management:** Agents benefit from concise tool descriptions and the ability to filter/paginate results. Design tools that return focused, relevant data."

不要因为出现 "Context Management" 就标 `HN`。这句话的行为对象是**写 MCP server 的人**，不是 agent 的运行时。正确标注：`TL`（工具设计接口建议）+ `MEN`。

**负例 B — 一次性约束不是运行时不变式**
> `pdf.SKILL.md#L171`：
> "**IMPORTANT**: Never use Unicode subscript/superscript characters … in ReportLab PDFs. The built-in fonts do not include these glyphs, causing them to render as solid black boxes."

强烈（"Never"）、可验证（渲染即知），但它是**工具层输出约束**：模型照做即可，不需要运行时维持任何状态。正确标注：`TL` + `INS`。若误标 `REQ`，会系统性高估 `HN`。

**负例 C — 环境事实不是执行控制**
> `xlsx.SKILL.md#L16`：
> "`openpyxl`, `pandas`, and `markitdown` are preinstalled — do not run `pip install` first; write the script and import directly."

这是**环境配置事实**（项目/镜像预装）。正确标注：`PC` + `INS`。只有在"要求运行时保证依赖隔离/安装"时才记 `HN-EXEC`。

### 2.3 正例 A — 上下文预算（`HN-CTX` + `INS`）

> `webapp-testing.SKILL.md#L14`：
> "**Always run scripts with `--help` first** to see usage. DO NOT read the source until you try running the script first and find that a customized solution is abslutely necessary. These scripts can be very large and thus pollute your context window. They exist to be called directly as black-box scripts rather than ingested into your context window."

- 为什么是 `HN-CTX`：它管理的是"模型看到什么、看多少"，即上下文预算。
- 为什么是 `INS` 不是 `MEC`：没有任何机制强制"不读源码"；合规完全靠模型自觉。
- 为什么不是 `SK`：它不是领域经验，而是执行约束；换一个任务、换一个 skill 依然成立。
- 张力：`BT1 = 1`（只说不做）。

### 2.4 正例 B — 进程生命周期（`HN-EXEC` + `MEC`）

> `webapp-testing.SKILL.md#L11-L12`：
> "**Helper Scripts Available**: - `scripts/with_server.py` - Manages server lifecycle (supports multiple servers)"

配合调用示例（`#L41`）：
> `python scripts/with_server.py --server "npm run dev" --port 5173 -- python your_automation.py`

- 为什么是 `HN-EXEC`：进程启停、端口就绪、多服务器编排属于执行控制。
- 为什么是 `MEC`：有可执行制品，且被明确要求直接以黑盒方式调用。
- 张力：`BT2 = 1`（影子实现，若目标 Harness 原生提供该能力则是冗余，否则是补偿——由成员4 判定）。

### 2.5 正例 C — 验证门禁与退出码契约（`HN-EVID` + `REQ`）

> `xlsx.SKILL.md#L23`：
> "**Zero formula errors.** Never ship while `recalc.py` reports `errors_found`; the one exception is under `not_computed` below."

> `xlsx.SKILL.md#L44-L46`：
> "**JSON with an `error` key instead of a `status` means nothing was recalculated**, and only that case exits non-zero — `errors_found` exits 0, so never treat a clean exit as a clean workbook."

- 为什么是 `HN-EVID`：它在定义"做对了"的证据与验收门禁。
- 为什么是 `REQ`：它**重新定义了退出码语义**——harness 通用的"exit 0 = 成功"在这里不成立。违反时无法靠重读指令发现，必须由外部检查或契约保证。
- `secondary_evidence = MEC`（有 `recalc.py` 实现计算），符合"取最强执行落点"规则。
- 张力：`BT3 = 1`（不变式的执行点是外部约定，Harness 未实现该契约）。

---

## 3. `hn_subtype`：六个 Harness 工程面

仅当 `class = HN` 时填写，必须**恰好一个**。

| 子类 | 判定问句 | 正例锚点 |
|---|---|---|
| `HN-CTX` | 是否在管理模型可见的上下文/记忆？ | `webapp-testing#L14` |
| `HN-EXEC` | 是否在管理进程、沙箱、审批、文件边界、超时？ | `webapp-testing#L11-L12` |
| `HN-ORCH` | 是否在管理多步/多代理的调度、重试、终止？ | 决策树/子代理/迭代上限类条款 |
| `HN-TOOL` | 是否在管理工具注册、选择、参数校验、权限？ | 工具命名/参数 schema/错误语义 |
| `HN-STATE` | 是否在管理工作区/会话的持久状态？ | 中间产物目录、断点续跑、状态文件 |
| `HN-EVID` | 是否在生成或校验"做对了"的证据？ | `xlsx#L23`、`#L44-L46` |

**边界**：一个条款同时管上下文与编排（如"先读完再决定"，既省上下文又控流程）→ 拆两条标签，或按主要执行点选一个并在 `notes` 写明。

---

## 4. `evidence_level`：四级证据

定义与判定测试见 `docs/03_conceptual_framework.md` §4。这里只给**操作口诀**：

```text
删掉这句，行为不变？            → MEN
出现 always/never/must + 行为，但没有可执行物？ → INS
有脚本/命令/可跑代码，且被要求直接执行？        → MEC
声明一条"无论如何都必须成立"的不变量，且违反后外部才可检测？ → REQ
```

**硬规则**：

1. `MEN` **不得**单独支撑一个 `HN` 标签（除非同一职责另有 `INS`/`MEC`/`REQ` 条目）。
2. `MEC` 需要**可执行证据**：能指到具体文件（`scripts/foo.py`）或具体命令（含参数），不能是伪代码。
3. `REQ` 需要**执行点论证**：在 `notes` 写一句"谁保证它"（运行时/工具链/外部脚本）。写不出 → 降为 `INS`。
4. 同一职责的 prose + script 并存 → `MEC`，`secondary_evidence` 记另一级。

---

## 5. 单元级维度

### 5.1 `granularity`（功能粒度）

| 代码 | 含义 | 判据 |
|---|---|---|
| `G1` | 原子操作 | 只讲一件事（如"合并 PDF"） |
| `G2` | 工作流 | 多步但有明确边界（如"起服务→截图→定位→执行"） |
| `G3` | 端到端协议 | 从输入到验收的完整流程（如"做一份财务模型"） |
| `G4` | 元/作者型 | 教 agent 如何写/改 skill（如 `skill-creator`） |

### 5.2 `scope`（适用范围）

| 代码 | 含义 |
|---|---|
| `S1` | 工具特定（只对某个库/CLI 成立） |
| `S2` | 项目特定（只对某个仓库/团队成立） |
| `S3` | 领域通用（某类任务通用，跨项目） |
| `S4` | Harness 无关（任何实现该规范的 agent 都适用） |

判定技巧：把 Skill 换到一个**不同 harness、不同仓库**的环境，内容是否仍然成立？成立 → `S3/S4`；不成立 → `S1/S2`。

### 5.3 `implementation_form`（实现形式）

| 代码 | 含义 | 证据 |
|---|---|---|
| `F1` | 纯 prose | 只有 `SKILL.md` |
| `F2` | prose + reference | 有 `*.md` 参考文件 |
| `F3` | prose + bundled script | 有 `scripts/*` |
| `F4` | 外部集成 | 依赖 MCP server / CLI 安装 / 外部服务 |
| `F5` | 混合 | 同时含 F3 与 F4，或 F2+F3 |

数据侧对照：`artifacts.has_scripts`、`has_references`、`sibling_count`、`sibling_bytes`。若二者冲突，以实际文件为准并在 `notes` 记录。

### 5.4 `description_quality`（辅助维度，不升格为核心）

| 代码 | 含义 | 判据 |
|---|---|---|
| `D0` | 缺失/无效 | 无 description 或无法解析 |
| `D1` | 泛泛而谈 | 只说"帮助处理 X"，无触发条件 |
| `D2` | 含触发条件 | 说明"何时使用"（"Use this skill whenever…"） |
| `D3` | 触发 + 范围 + 反例 | 明确该用/不该用的边界（如 `xlsx#L3` 的 "Do NOT trigger when…"） |

---

## 6. 无法判断与证据不足

### 6.1 单元级 `undetermined = 1` 的情形

| `reason_code` | 含义 | 处理 |
|---|---|---|
| `UND-AMB` | 条款跨类且执行落点确实无法判定 | 保留最可能的类 + 标记，进入裁决池；**不计入无争议统计** |
| `UND-TRUNC` | 内容被截断（`composition_truncated=1`、正文缺失） | **排除**出分析集，记入 `excluded_units.csv` |
| `UND-MISSING` | `content` 为空或非 UTF-8 | 排除 |
| `UND-CONFLICT` | 双人标注冲突且裁决未完成 | 暂不计入，裁决后清除标记 |
| `UND-NOINFO` | 正文只有一句"见上文"，无实质内容 | 排除（记为 empty-skill） |

### 6.2 禁止的"糊弄"做法

1. 用 `SK` 兜底一切判不清的条款（会把 `HN` 系统性低估）。
2. 因为"只有一句话"就记 `MEN` 而不看它是否在指挥行为。
3. 因为脚本存在就给整个 Skill 记 `MEC`（证据等级是**标签级**的）。

---

## 7. 混合职责

1. 一个 Skill 可有多个 `class` 标签；**不得**为统计方便强行归单类。
2. `primary_class` 是派生字段（规则见 `03` §6），只用于可视化。
3. 报告时必须同时给出：标签级占比、技能级出现率、混合度（≥2 类 / ≥3 类比例）。
4. 争议样本（`UND-AMB`）单独报告数量，不混入主结果。

---

## 8. 先导标注与一致性

### 8.1 先导流程（40 条）

| 步骤 | 内容 | 负责人 |
|---|---|---|
| P1 | 从 `analysis_units.csv` 分层抽 40 条（`canonical`/`skills-dir`/`other` × `has_scripts` × 复制量四分位） | M2 |
| P2 | 前 8 条**共同标注 + 逐条讨论**（校准） | M3 + M4 + M1 |
| P3 | 其余 32 条**独立**双标 | M3 + M4 |
| P4 | 计算一致性（见 8.3），列出全部分歧 | M5（脚本）/ M1（解读） |
| P5 | 修订 Codebook → v1.1 → 冻结 | M1 |

### 8.2 主样本（400 条）

- M3 全量标注；M4 独立标注**随机 20%（80 条）**，随机种子固定为 `20261206`。
- 双标子集的分歧全部裁决；单标部分由 M3 自检 + M1 抽检 10%。

### 8.3 一致性指标与阈值

| 维度 | 指标 | 可接受 | 目标 |
|---|---|---|---|
| `class` 每类是否出现（4 个二值变量） | Cohen's κ | ≥0.67 | ≥0.80 |
| `hn_subtype` | Cohen's κ（6 类） | ≥0.60 | ≥0.75 |
| `evidence_level` | 加权 κ（ordinal，线性权重） | ≥0.60 | ≥0.75 |
| 多标签整体 | Krippendorff's α（nominal） | ≥0.67 | ≥0.80 |
| `granularity` / `scope` | κ | ≥0.60 | ≥0.75 |

未达标 → 不停工，但必须在论文中如实报告，并把结论降级为"exploratory"（写入 `07_validity_and_ethics.md`）。

### 8.4 分歧裁决

1. 分歧不是"谁对谁错"，而是 Codebook 的漏洞 → 先判断是否需要新增规则。
2. 裁决记录：`results/reports/adjudication_<date>.md`，含 `unit_id`、两方标签、裁决结果、理由、规则变更。
3. 若同一类分歧出现 ≥3 次 → 必须改 Codebook 并升版本。

---

## 9. 版本与变更

| 版本 | 日期 | 变更 | 影响 |
|---|---|---|---|
| v1.0 | 2026-12-06 | 初版：四类 + 六子类 + 四级证据 + 四张力 + 真实正反例 | 用于先导 40 条 |

**变更流程**（强制）：

1. 提出变更（任何人）→ 写 `docs/decision_log.md` 的 `DL-xxx` 提案。
2. 说明影响的维度、是否需要重标、重标成本。
3. M1 确认 → 改本文件版本号（v1.1、v1.2…）→ 在 §9 表格追加一行。
4. 若规则变更影响已有标签 → **重标**受影响样本，旧标签保留在 `labels_archive/`。

---

## 10. 标注记录格式（CSV）

### 10.1 `data/processed/labels_long_<annotator>.csv`（标签级，长表）

| 列 | 说明 |
|---|---|
| `unit_id` | `SK-0001` 形式的稳定编号（由 `file_sha` 前 10 位派生） |
| `label_id` | `SK-0001-L01` |
| `class` | `HN` `SK` `TL` `PC` |
| `hn_subtype` | `class=HN` 时必填，否则空 |
| `evidence_level` | `MEN` `INS` `MEC` `REQ` |
| `secondary_evidence` | 可空 |
| `evidence_quote` | ≤200 字符原文，逐字 |
| `evidence_locator` | `SKILL.md#L14` / `scripts/with_server.py#L3-L9` |
| `confidence` | 1–3（3 = 确定） |
| `notes` | 判定理由；`REQ` 必须写"谁保证" |

### 10.2 `data/processed/unit_meta_<annotator>.csv`（单元级）

| 列 | 说明 |
|---|---|
| `unit_id` `file_sha` `repo_full_name` `path` | 数据键 |
| `granularity` `scope` `implementation_form` `description_quality` | 见 §5 |
| `tension_bt1` … `tension_bt4` `tension_count` | 0/1 与合计 |
| `undetermined` `reason_code` | 见 §6 |
| `annotator` `round` `annotated_at` | 溯源 |

两表由 `src/annotation/label_schema.py` 校验；不合规的标注**不允许**进入 `results/`。

---

## 11. 快速自检清单（每标 10 条做一次）

- [ ] 每个 `HN` 标签都有 `hn_subtype`？
- [ ] 每个 `HN` 标签都能回答"运行时必须保证什么"？
- [ ] 有没有把"提到"当成"要求"（`MEN` 升级）？
- [ ] 有没有把"输出约束"当成"运行时不变式"（`INS` → `REQ` 升级）？
- [ ] `MEC` 是否指向真实可执行文件/命令？
- [ ] `evidence_quote` 是否逐字、可定位、≤200 字符？
- [ ] 混合职责是否拆成多条，而不是强行单类？
- [ ] `undetermined` 是否写了 `reason_code`？
