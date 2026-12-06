# 06 · 五人协作与任务管理（Team Workflow）

- 文档状态：v1.0（2026-12-06）
- 主责：成员1
- 配套：`tasks/phase1|2|3/README.md`（任务书）、`docs/team_status.md`（看板）、`CONTRIBUTING.md`（Git 规范）

## 1. 分工（固定，不得自行调换）

| 成员 | 角色 | 分支 | 负责范围 | 不做 |
|---|---|---|---|---|
| **M1** | 研究负责人 | `member1/coordination` | 研究框架、RQ、Codebook、文献、项目管理、论文整合、分歧裁决 | 不代替 M2/M3/M4/M5 做各自执行 |
| **M2** | 数据工程 | `member2/data` | GitSkills 下载/清洗/去重/关联、`analysis_units.csv`、字段字典 | 不做语义标注、不做统计结论 |
| **M3** | Skill 内容分析 | `member3/annotation` | 样本抽取（与 M2）、职责标注、证据留存、RQ1 分析 | 不写统计分析代码、不改数据管道 |
| **M4** | Harness 源码研究 | `member4/harness` | 3 个 Harness 源码调查、六工程面映射、双人标注核验 | 不做 RQ3 统计 |
| **M5** | 统计分析 | `member5/analysis` | 复用/共现/重叠、统计检验、图表、`results/` | 不手工改数据、不自行定义标签 |

**共同义务**：每 24 小时更新 `docs/team_status.md`（截止前 12 小时一次）；任何口径变更先走 `docs/decision_log.md`。

## 2. 依赖图（关键路径）

```text
M2 analysis_units.csv ──┬──> M3 标注（400） ──┐
                        │                     ├──> M5 统计 ──> M1 论文
M4 harness 映射 ────────┴──> M3/M4 双标核验 ──┘
        │
        └──> BT2 冗余/补偿判定（RQ2 必要输入）
```

**关键路径**：M2（12-07）→ M3 先导（12-08）→ Codebook 冻结（12-09）→ 主标注（12-15）→ M5（12-20）→ 论文（12-22）。
任何一环延误 12 小时以上，M1 立即启动降级（`docs/00_project_overview.md` §6）。

## 3. 统一交付接口（硬契约）

### 3.1 数据接口（M2 → 全体）

- **唯一入口**：`data/processed/analysis_units.csv`，字段见 `docs/05_data_protocol.md` §3.1。
- 只读：任何人不得手工编辑；需变更字段 → 提 `DL` → M2 改脚本重生成。
- 必带元数据：`data_version`、`generated_at`、`script_sha`、`row_count`、`table_sha256`。

### 3.2 标注接口（M3/M4 → M5）

- `data/processed/labels_long_<annotator>.csv` + `unit_meta_<annotator>.csv`（schema 见 Codebook §10）。
- 每条标签必须有 `evidence_quote` + `evidence_locator`；缺失 → 校验器拒绝。
- 最终裁决表：`data/processed/labels_final.csv`（M1 产出，M5 唯一可用输入）。
- **禁止**使用未裁决的原始双标表做统计。

### 3.3 Harness 接口（M4 → M3/M5）

`data/interim/harness_subsystem_map.csv` 字段：

```text
harness            codex-cli | gemini-cli | opencode
harness_version    tag/commit
subsystem          HN-CTX | HN-EXEC | HN-ORCH | HN-TOOL | HN-STATE | HN-EVID
native_support     native | partial | absent
source_paths       文件路径（多个用 ; 分隔）
mechanism_summary  ≤300 字符
evidence_snippet   ≤200 字符
verified_by        M4
```

另提供 `results/reports/harness_case_studies.md`：每个 Harness 一节（版本、语言、扩展面、六个工程面的实现位置、与 Skill 侧的对应）。

### 3.4 统计接口（M5 → M1）

- 所有表落 `results/tables/`，命名 `<rq>_<content>.csv`（如 `rq1_prevalence.csv`）。
- 每张表同目录一个 `<name>.meta.json`：数据版本、脚本、参数、生成时间、行数、SHA-256。
- 图落 `results/figures/`，脚本在 `src/analysis/`，**不得**用交互式工具手改图。
- 论文中只允许引用带 `.meta.json` 的表。

## 4. 交付物与验收（每人）

| 成员 | 交付物 | 验收标准 | 截止 |
|---|---|---|---|
| M1 | 仓库、docs 00–07、Codebook、论文骨架、`LEADER_WORK_REPORT.md` | `make check` 通过 | 12-06 |
| M2 | `analysis_units.csv` + `exclusions.csv` + 数据报告 | Q1–Q8 全过 | 12-07 |
| M3 | 40 先导标注 → 400 主标注 + RQ1 描述 | 证据完整率 100%、κ 达标或已说明 | 12-15 |
| M4 | 3 Harness 调查 + `harness_subsystem_map.csv` + 80 条双标 | 每个 `native` 判定有源码路径 | 12-15 |
| M5 | RQ1–RQ3 表 + 3 张主图 + 统计报告 | 每表有 meta、可一键重跑 | 12-20 |

## 5. 评审与裁决

1. **双人标注**：先导 100%、主样本 20%；分歧全部裁决。
2. **Cross-review**：M2 的数据脚本由 M5 复核；M5 的统计脚本由 M2 复核；M4 的 Harness 判定由 M3 抽查 10%。
3. **裁决层级**：标注分歧 → M1；数据口径 → M1 + M2；统计方法 → M1 + M5；论文结论 → M1。
4. **裁决留痕**：`results/reports/adjudication_<date>.md`，并在 `decision_log.md` 记一行摘要。

## 6. 沟通与节奏

| 事项 | 方式 | 频率 |
|---|---|---|
| 进度 | `docs/team_status.md` | 24h |
| 阻塞 | 任务书"阻塞问题"列 + 看板置顶 | 立即 |
| 口径争议 | `decision_log.md` 提案 | 立即 |
| 同步会 | 15 分钟站会（12-07 起每日） | 每日 |
| 冻结检查 | `make check` + 清单 | 12-09 / 12-22 |

## 7. 看板字段（每人只填 5 项）

1. 已完成工作；2. 正在进行；3. 产生的文件/结果；4. 当前问题；5. 下一步计划。
（模板与当前状态见 `docs/team_status.md`）

## 8. 禁止事项（协作层面）

1. 各自创建不兼容的数据格式（如自定义 JSON 标签文件）。
2. 重复处理同一批 Skill（M3 与 M5 都去抽样）。
3. 使用不同版本的 Codebook 标注（版本号必须写进标签表 `round` 字段，如 `v1.1`）。
4. 把聊天里的数字直接写进论文（必须来自 `results/tables/`）。
5. 未经 M1 确认修改已冻结的 RQ / 分类 / 筛选规则。
