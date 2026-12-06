# 01 · 研究问题（Research Questions）

- 文档状态：**v1.0 · 冻结**（2026-12-06，DL-002）
- 修改权限：仅成员1，且必须先在 `docs/decision_log.md` 记录
- 粒度、适用范围、实现形式、跨仓库复用、Description **只作辅助分析维度**，不得升格为新的核心 RQ

## 0. 三个 RQ 的关系

```text
RQ1  What  ── 基础描述：Skill 里到底装了什么
  │
  ▼
RQ2  Where ── 论文核心：哪些"装的东西"其实是 Harness 的活，交叉在哪
  │
  ▼
RQ3  Why-ish ── 辅助解释：什么特征与这种分配/边界问题相关（只谈关联）
```

- **RQ1 是基础描述**，回答"有什么"，为 RQ2 提供分母。
- **RQ2 是论文核心**，是审稿人判断贡献的唯一位置；Results 中必须占 ≥50% 篇幅。
- **RQ3 是辅助解释**，即使数据不足也可降级为描述性报告，不影响论文成立。

---

## RQ1（基础描述）

> **RQ1. What capabilities and responsibilities do real-world agent skills encapsulate?**

### 操作化

分析单元：一条**唯一 Skill 内容**（`file_sha` 去重后的 representative，`dedup_primary = 1`）。

对每个单元，按 `docs/03_conceptual_framework.md` 的四类职责做**多标签**判定：

| 代码 | 类别 | 判定问题 |
|---|---|---|
| `HN` | Harness-native | 这条内容是否在要求"运行时"保证某种执行控制/上下文/编排/工具路由/状态/证据能力？ |
| `SK` | Skill-native | 是否在提供任务知识、领域经验、判断准则、行为流程？ |
| `TL` | Tool/Action | 是否在描述具体操作接口、参数、库/CLI 的确定性用法？ |
| `PC` | Project Context | 是否在描述项目环境、路径、构建命令、团队约定、配置？ |

### 报告量（预注册）

1. 四类的**技能级出现率**（`P(class present)`），带 Wilson 95% CI。
2. 四类的**标签级占比**（`#labels of class / #labels total`），说明"提及密度"。
3. 每类内部的**证据等级分布**（MEN/INS/MEC/REQ）。
4. 按 `location_class`（canonical / skills-dir / other）与 `has_scripts` 分层的出现率。
5. 混合职责比例：一个 Skill 同时带 ≥2 类的比例；带 ≥3 类的比例。

### 已知基线（用于对照，不是本研究结果）

- 官方样例中 50.5% 文件是逐字复制品 → 说明"内容级"分析必须去重，否则会高估模板型职责。
- 86.6% 唯一内容带有效 front matter → 说明多数 Skill 遵循格式约定。

---

## RQ2（论文核心）

> **RQ2. How much of skill content re-implements harness-native responsibilities, and where do the intersections lie?**

### 核心指标

| 指标 | 定义 | 用途 |
|---|---|---|
| **HN prevalence** | `P(HN present)`，带 CI | "有多少 Skill 在干 Harness 的活" |
| **HN share** | `HN 标签数 / 全部标签数` | "Harness 职责占 Skill 内容的比例" |
| **Harness leakage rate** | 带 ≥1 个 `HN` 标签、且该标签能被映射到某个 Harness 子系统的 Skill 比例 | RQ2 主结论 |
| **Shadow implementation rate** | `HN` 标签中证据等级为 `MEC` 的比例 | "是否真的用代码实现，而非只写一句要求" |
| **Assertion-without-mechanism rate** | `HN` 标签中证据等级为 `INS`/`REQ` 且无 `MEC` 的比例 | 边界张力 BT1 的量化 |
| **Intersection matrix** | `HN` 子类 × Harness 子系统 的计数矩阵 | "交叉在哪" |

### 六个 Harness 子系统（HN 子类，详见 `03_conceptual_framework.md` §3）

`HN-CTX`（上下文/记忆）· `HN-EXEC`（执行控制/沙箱/审批）· `HN-ORCH`（循环/重试/子代理编排）· `HN-TOOL`（工具注册/路由/权限）· `HN-STATE`（会话与持久状态）· `HN-EVID`（日志/追踪/验证证据）。

### 交叉分析（必须做，否则 RQ2 不完整）

1. **HN 子类 × 证据等级** 列联表（哪类 Harness 职责最常被"只说不做"）。
2. **HN 子类 × 是否 bundles script**（代码化是否集中于某几类）。
3. **与 3 个 Harness 源码对照**：对每个 `HN` 标签，标注该 Harness 是否**原生提供**该能力（`native` / `partial` / `absent`）。`native` 且 Skill 又实现的，记为 **redundant re-implementation**。
4. **代表性子样本**：从 400 条中取 20 条最富 HN 的 Skill 做定性描述（论文中 1 个段落 + 1 个例子）。

### 判据上的一条红线

> **Mention ≠ Mechanism。** 一句"注意上下文长度"不算 Harness 职责；只有指向具体执行安排（"不要读源码"、"用脚本管理生命周期"、"recalc 不过不许交付"）才算，并按证据等级降级。

---

## RQ3（辅助解释）

> **RQ3. Which factors are associated with skill–harness responsibility allocation and potential boundary problems?**

### 自变量（8 个，全部可从数据直接得到，不需额外标注）

| 变量 | 来源字段 | 类型 |
|---|---|---|
| `body_chars` | `artifacts.body_chars` | 连续（log） |
| `has_scripts` | `artifacts.has_scripts` | 二值 |
| `sibling_count` | `artifacts.sibling_count` | 计数 |
| `location_class` | `artifacts.location_class` | 三分类 |
| `repo_stars` | `repos.stars` | 连续（log1p） |
| `repo_language` | `repos.language` | 分类 |
| `copy_count` | `COUNT(*) GROUP BY file_sha` | 计数（log1p） |
| `description_quality` | 标注维度 `D0–D3` | ordinal |

### 因变量（3 个）

1. `hn_present`（二值）——是否涉及 Harness 职责；
2. `hn_share`（0–1）——Harness 职责占比；
3. `tension_count`（0–4）——边界张力指标个数（定义见 `03` §5）。

### 分析计划

| 问题 | 方法 | 报告 |
|---|---|---|
| 连续变量与 `hn_share` | Spearman ρ（非正态，且不假设线性） | ρ + 95% bootstrap CI |
| 分类变量与 `hn_present` | Fisher 精确检验（小格）或 χ²；效应量 Cramér's V | p + V |
| `description_quality` 与 `hn_present` | Cochran–Armitage 趋势检验 | p-trend |
| 多因素 | 探索性 logistic 回归，**仅当**每个预测因子事件数 ≥10 | OR + CI，明确标注 exploratory |

多重比较：同一 RQ 内 Holm 校正，α = 0.05。**不做因果表述**，统一用 "associated with"。

### 预注册的方向性预期（可被推翻）

- H3a：`has_scripts = 1` 的 Skill 的 `hn_share` 更高（代码化伴随职责下沉）。
- H3b：`copy_count` 高的 Skill 更倾向 `HN-EVID`/`HN-CTX`（模板化的是"验证/上下文"话术）。
- H3c：`body_chars` 越大，`tension_count` 越高（长文档更容易许下运行时无法保证的承诺）。

> 这三条是**预期**，不是结论。若数据不支持，如实报告"未观察到关联"。

---

## 4. 明确不回答的问题（Out of Scope）

1. Skill 的**效用**（是否提升任务成功率）——SkillsBench 已做，且需运行模型，成本不可承受。
2. Skill 的**安全性**（恶意代码、供应链）——只在伦理章节讨论数据边界。
3. Harness 的**性能**——不做 benchmark。
4. **因果**：不回答"是不是因为缺 Harness 能力才写进 Skill"。

## 5. 冻结声明

以上 RQ 文本、指标定义、自变量集合、统计方法为 **v1.0 冻结**内容。任何变更：

1. 在 `docs/decision_log.md` 新增 `DL-xxx`；
2. 说明是否影响已标注样本（若影响 → 重标）；
3. 由成员1 确认后升版本号（`v1.1`）。

未记录的变更一律视为违规（见 `AGENTS.md`）。
