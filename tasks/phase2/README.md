# Phase 2 · 数据、标注与 Harness 对照（2026-12-07 → 12-16）

阶段目标：产出**可被统计**的 400 条最终标签 + 3 个 Harness 的子系统映射。
主责：M2（数据）、M3（标注）、M4（Harness）。验收：M1。

> 所有任务遵守 `docs/05_data_protocol.md` 与 `docs/04_annotation_codebook.md`；
> 任何字段或规则变更必须先提 `DL`。

---

## T2-01 · 获取并校验数据

- **负责人**：M2
- **目标**：得到可用的 GitSkills 样例库（Tier-S）或全量库（Tier-F）
- **前置**：T1-02；网络可达（HTTPS）
- **操作**：
  1. 从 `https://github.com/giuseppedestefanis/gitskills-sample` 页面下载 `agent_skills_sample.zip`，解压到 `data/raw/gitskills/agent_skills_sample.db`；
  2. 若走 Tier-F：`curl -L "https://zenodo.org/records/21875637/files/agent_skills_release.db?download=1"`，校验 md5 = `b058631fb1926efac6e82a4706646742`；
  3. 记录文件大小、SHA-256、获取时间到 `results/reports/data_report.md`
- **输入**：`docs/05_data_protocol.md` §1/§8
- **输出**：`data/raw/gitskills/*.db`（不入库）、`results/reports/data_report.md`
- **验收**：`sqlite3` 能查 `SELECT COUNT(*) FROM artifacts`，数值与官方说明一致（样例 29,786 / 全量 3,797,117）
- **状态**：⏳ 待执行
- **阻塞**：B-01（git clone 被 reset，只能页面手动下载）

## T2-02 · 实现分析单元生成脚本

- **负责人**：M2
- **目标**：从四表生成 `analysis_units.csv`
- **前置**：T2-01
- **操作**：按 `docs/05_data_protocol.md` §3.2 的筛选条件实现 SQL（`dedup_primary=1`、`frontmatter_valid=1`、`filename='SKILL.md'`、`composition_truncated=0`、`body_chars>=200`）；`copy_count` 用窗口/聚合计算；填 `data_version` 等元数据
- **输入**：`data/raw/gitskills/*.db`
- **输出**：`data/processed/analysis_units.csv`、`data/interim/exclusions.csv`
- **验收**：Q1–Q8 全过（`docs/05_data_protocol.md` §5）；重跑结果 SHA-256 一致
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-01

## T2-03 · 400 条分层抽样 + 40 条先导

- **负责人**：M2（脚本）/ M3（确认样本可用）
- **目标**：给出可复现的抽样清单
- **前置**：T2-02
- **操作**：按 `location_class(3) × has_scripts(2) × copy_count 四分位(4)` 分层比例分配（每层 6–40）；种子 `20261206`；标 `in_sample=1`、`sample_stratum`；另抽 40 条 `pilot=1`
- **输入**：`analysis_units.csv`
- **输出**：更新的 `analysis_units.csv`（含 `in_sample`/`sample_stratum`）、`data/interim/pilot_units.csv`
- **验收**：n=400、24 层、种子固定可复现；先导 40 条覆盖全部 3 个 `location_class` 与 `has_scripts` 两类
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-02

## T2-04 · 数据接口交接

- **负责人**：M2
- **目标**：让 M3/M5 不改一行 SQL 就能用
- **前置**：T2-03
- **操作**：写 `results/reports/data_report.md`（行数、排除统计、分层分布、字段说明、已知限制）；在 `docs/team_status.md` 更新
- **输入**：T2-02/T2-03 产物
- **输出**：`results/reports/data_report.md`
- **验收**：报告含"n 的三种计数（出现/唯一/分析单元）"与排除闭合表；M3 能据此直接抽样
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-03

## T2-05 · 先导标注（40 条，双人）

- **负责人**：M3（主）/ M4（副）
- **目标**：校准 Codebook，产出 κ 基线
- **前置**：T2-03、T1-05
- **操作**：前 8 条共同标注并逐条讨论；其余 32 条独立双标；按 Codebook §10 的 CSV 格式落盘；M5 出 κ 报告
- **输入**：`pilot_units.csv`、Codebook v1.0
- **输出**：`data/processed/labels_long_annotation.csv`、`unit_meta_annotation.csv`、`labels_long_harness_pilot.csv`、`results/reports/pilot_kappa.md`
- **验收**：每条标签有 `evidence_quote` + `evidence_locator`；κ 报告含 4 类 presence κ、`evidence_level` 加权 κ、α
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-03、T1-05

## T2-06 · Codebook v1.1 冻结

- **负责人**：M1（依 T2-05 结果）
- **目标**：把先导暴露的歧义写进规则
- **前置**：T2-05
- **操作**：汇总 ≥3 次重复出现的分歧 → 新增裁决规则 → 升版本 → 记录 `DL-015+`；若规则变化影响已标样本则重标
- **输入**：`pilot_kappa.md`、`adjudication_*.md`
- **输出**：`docs/04_annotation_codebook.md` v1.1、`docs/decision_log.md` 新条目
- **验收**：v1.1 有 §9 版本记录行；每条新规则有真实例子
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-05

## T2-07 · Harness 源码调查（3 系统 × 6 工程面）

- **负责人**：M4
- **目标**：为 `HN` 标签提供 `native/partial/absent` 判定依据
- **前置**：DL-007；可获取源码
- **操作**：钉死版本（tag/commit）；对 Codex CLI、Gemini CLI、OpenCode 分别定位上下文管理、执行控制、编排、工具面、状态、证据六类实现；每个判定写源码路径 + ≤200 字符证据片段；维护映射表
- **输入**：3 个仓库源码、`docs/03_conceptual_framework.md` §3
- **输出**：`data/interim/harness_subsystem_map.csv`、`results/reports/harness_case_studies.md`
- **验收**：3 × 6 = 18 行，每行有 `harness_version`、`native_support`、`source_paths`、`evidence_snippet`；抽查 10% 可复现
- **状态**：⏳ 待执行
- **阻塞**：无（源码可获取性需首日确认）

## T2-08 · 主样本标注（400 条）

- **负责人**：M3
- **目标**：完成全量单标 + 建双标子集
- **前置**：T2-06（v1.1 冻结）
- **操作**：按 Codebook 固定顺序标注；`round` 字段写 `v1.1`；每 50 条回看 5 条；不确定的写 `undetermined` + `reason_code`
- **输入**：`analysis_units.csv`（`in_sample=1`）、Codebook v1.1
- **输出**：`data/processed/labels_long_annotation.csv`、`unit_meta_annotation.csv`
- **验收**：400 条全覆盖；证据完整率 100%；`undetermined` 比例 ≤10% 且全部有 reason_code
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-06

## T2-09 · 双标核验（80 条随机子集）

- **负责人**：M4
- **目标**：给出可报告的一致性
- **前置**：T2-08
- **操作**：随机种子 `20261206` 抽 80 条；独立标注（不看 M3）；与 M3 结果比对
- **输入**：M3 的标注（仅在比对阶段可见）
- **输出**：`data/processed/labels_long_harness_main.csv`、`unit_meta_harness_main.csv`、`results/reports/interrater_main.md`
- **验收**：80 条全标；报告 κ/α 与分歧清单（unit_id + 两方标签 + 理由）
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-08

## T2-10 · 分歧裁决与最终标签表

- **负责人**：M1
- **目标**：产出 M5 唯一可用的 `labels_final.csv`
- **前置**：T2-09
- **操作**：逐条裁决；必要时回查原文；记录理由与规则变更；合并单标与双标
- **输入**：M3/M4 标注、Codebook
- **输出**：`data/processed/labels_final.csv`、`data/processed/unit_meta_final.csv`、`results/reports/adjudication_<date>.md`
- **验收**：无 `UND-CONFLICT`；`labels_final` 通过 `src/annotation/label_schema.py` 校验；裁决前一致率已记录
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-09

---

## Phase 2 出口检查（12-16）

- [ ] `analysis_units.csv` 可重跑且 SHA 一致
- [ ] 400 条标签证据完整率 100%
- [ ] κ/α 已报告（含未达标说明，若有）
- [ ] `harness_subsystem_map.csv` 18 行完整
- [ ] `labels_final.csv` 通过校验器
- [ ] `docs/team_status.md` 已更新
