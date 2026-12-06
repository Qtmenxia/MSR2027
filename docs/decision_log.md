# 决策日志（Decision Log）

规则：
1. 任何影响**研究口径、数据、标注、统计、论文结论**的变更都必须在此登记。
2. 格式：`DL-xxx` | 日期 | 决策 | 原因 | 影响范围 | 确认人。
3. 追加记录，**不得删除或改写历史条目**；若推翻旧决策，新增一条并注明 `Supersedes: DL-xxx`。
4. 未登记的变更视为违规（见 `AGENTS.md`）。

---

## DL-001 · 仓库位置与初始化方式

- **日期**：2026-12-06
- **决策**：在研究父目录 `F:\programs\MSR` 下新建唯一仓库 `msr2027-skill-harness-boundary/`，`git init -b main`；**不**把父目录变成仓库；**不**创建任何远程仓库。
- **原因**：父目录只有任务书与一条忽略规则，不是项目；`git status` 确认此前无仓库。GitHub 无授权地址，且本机 `git clone` 被阻断（`WORKSPACE_AUDIT.md` §4.1）。
- **影响**：所有成员在此目录内工作；`*instruct*.md` 仍被忽略。
- **确认人**：M1

## DL-002 · 冻结三个 RQ

- **日期**：2026-12-06
- **决策**：采用任务书给定的 RQ1/RQ2/RQ3 原文；RQ1 = 基础描述，RQ2 = 论文核心，RQ3 = 辅助解释。粒度、范围、实现形式、跨仓库复用、Description 仅作辅助维度。
- **原因**：任务书明确；范围可控，符合 4 页 short paper。
- **影响**：`docs/01_research_questions.md` v1.0；论文结构。
- **确认人**：M1

## DL-003 · 四类职责 + 六级 Harness 工程面 + 四级证据

- **日期**：2026-12-06
- **决策**：`HN` / `SK` / `TL` / `PC` 四类，判定顺序 `PC→TL→HN→SK`，判据为 **enforcement locus（谁必须保证）**；`HN` 细分为 `HN-CTX/EXEC/ORCH/TOOL/STATE/EVID`；证据 `MEN/INS/MEC/REQ`；边界张力 `BT1–BT4`。
- **原因**：需要一个**可标注、可复现**的判据，而不是"看起来像 Harness"的直觉；四类与已有文献（Harness 子系统、skill harnessing 四层、AG-IR 的 cognition/mechanism）可对齐。
- **影响**：Codebook v1.0 的全部规则；论文 §3。
- **确认人**：M1

## DL-004 · 分析单位 = 唯一内容（file_sha）

- **日期**：2026-12-06
- **决策**：主分析单位为 `file_sha` 去重后的 representative；文件出现次数只用于 RQ3 的 `copy_count`，不用于加权主结果；另报分层加权敏感性分析。
- **原因**：50.5% 文件是逐字复制品；以出现次数为单位会让模板型职责被系统性放大。
- **影响**：`analysis_units.csv`、所有 n 的表述、RQ1/RQ2 的分母。
- **确认人**：M1

## DL-005 · 样本量与抽样设计

- **日期**：2026-12-06
- **决策**：主样本 **n = 400**，按 `location_class(3) × has_scripts(2) × copy_count 四分位(4)` = 24 层比例分配，每层 6–40；随机种子 `20261206`；先导 40 条从同一抽样框抽取。
- **原因**：n=400 时最坏情况 95% CI ≈ ±4.9pp；17 天工期内双人标注可完成（400 × 5 分钟 × 2 ≈ 67 人时）。
- **影响**：M2 抽样脚本、M3 工作量、RQ3 检验力。
- **确认人**：M1

## DL-006 · Codebook 先导—冻结流程与一致性阈值

- **日期**：2026-12-06
- **决策**：先导 40 条（前 8 条共同校准）→ 计算 κ → 修订为 v1.1 → **冻结**；主样本 M3 全量 + M4 抽 20%（80 条）双标。阈值：`class` κ ≥ 0.67（目标 0.80）、`evidence_level` 加权 κ ≥ 0.60、多标签 α ≥ 0.67。未达标不停工，但结论降级为 exploratory 并如实报告。
- **原因**：既保证质量，又不让完美主义拖死 17 天工期。
- **影响**：M3/M4 工作流、论文 Method 与 Threats。
- **确认人**：M1

## DL-007 · Harness 案例选择：Codex CLI / Gemini CLI / OpenCode

- **日期**：2026-12-06
- **决策**：选择 3 个**开源** Harness 做源码调查：`openai/codex`（Codex CLI）、`google-gemini/gemini-cli`（Gemini CLI）、`sst/opencode`（OpenCode）。Claude Code 仅作文本对照，不做源码判定。
- **原因**：三者均为宽松许可、可获取源码、且被 [HarnessEng] 的 11 系统样本覆盖，便于交叉验证；闭源系统无法核实 `native/partial/absent`。
- **影响**：M4 工作范围；RQ2 的 `native` 判定；BT2 冗余/补偿分类。
- **确认人**：M1

## DL-008 · 论文格式与页预算

- **日期**：2026-12-06
- **决策**：`\documentclass[10pt,conference]{IEEEtran}`，禁止 `compsoc*`；正文 ≤4 页 + 参考文献 1 页；预算 Introduction 0.5 / Related 0.5 / RQ+Method 1.0 / Results 1.0 / Discussion 0.4 / Ethics+Threats+Conclusion 0.6。不改任何格式参数。
- **原因**：官方 CFP 明确，违反可能 desk reject。
- **影响**：`paper/`、`make check`。
- **确认人**：M1

## DL-009 · 统计方法与报告规范

- **日期**：2026-12-06
- **决策**：比例用 Wilson CI；连续变量用 Spearman ρ + bootstrap CI；分类关联用 Fisher/χ² + Cramér's V；RQ3 内 Holm 校正 α=0.05；多因素 logistic 回归仅作 exploratory 且事件数 ≥10/变量；**禁止因果表述**。
- **原因**：数据为非随机样本、变量多为偏态/计数，参数检验假设不成立。
- **影响**：M5 全部表格；论文 Results/Discussion 措辞。
- **确认人**：M1

## DL-010 · 文献只认已核验条目

- **日期**：2026-12-06
- **决策**：只有 `literature/literature_matrix.csv` 中 `verification_status = verified` 的条目才能进入 `paper/references.bib`。本轮 7 篇指定文献 + 2 篇补充文献均已通过 arXiv Atom API / Zenodo / ACM DOI 核验（核验日期 2026-12-06）。
- **原因**：任务书明确禁止编造；此前聊天中的作者/年份/DOI 一律视为未验证。
- **影响**：`literature/`、`paper/references.bib`。
- **确认人**：M1

## DL-011 · 数据版本与两级获取策略

- **日期**：2026-12-06
- **决策**：数据版本钉死 `gitskills-v1.0.0-2026-07`（DOI 10.5281/zenodo.21875637）。默认 Tier-S（官方样例 277 MB，13,000 唯一内容）；Tier-F（全量 44.4 GB）仅在时间允许时用于稳健性检验。只走 HTTPS，校验 md5。
- **原因**：17 天工期 + 44.4 GB 不可行；样例与全量同 schema、同不变量。
- **影响**：`docs/05_data_protocol.md`、论文 Method 的数据描述。
- **确认人**：M1

## DL-012 · 不推送远程仓库

- **日期**：2026-12-06
- **决策**：本阶段不创建/不推送任何远程仓库；不公开数据与代码。投稿时按需使用匿名镜像。
- **原因**：无授权地址；双盲要求；本机 Git 身份为个人账号。
- **影响**：协作方式（本地分支 + 人工合并）。
- **确认人**：M1

## DL-013 · `body_chars ≥ 200` 纳入阈值

- **日期**：2026-12-06
- **决策**：分析单元要求 `body_chars ≥ 200`，排除空壳/一句话 Skill；排除数量记入 `data/interim/exclusions.csv`。
- **原因**：过短文本无法承载职责陈述，会引入大量 `UND-NOINFO`；200 字符约 30–50 个英文词，是"有实质指令"的下限。
- **影响**：分析集规模；需在论文 Method 报告排除数。
- **确认人**：M1

## DL-014 · 不使用 LLM 作为最终标注者

- **日期**：2026-12-06
- **决策**：允许 LLM 做预标注/辅助检索，但 100% 人工复核；最终标签必须由人确认。
- **原因**：任务书与 `AGENTS.md` 明确禁止把未核验的 LLM 分类当结论；且 Codebook 的 κ 检验需要人类判断。
- **影响**：M3 工作流；论文 Method 披露。
- **确认人**：M1

---

## DL-015 · 远程仓库：GitHub `Qtmenxia/MSR2027`，已推送

- **日期**：2026-12-06
- **决策**：以 `https://github.com/Qtmenxia/MSR2027.git` 为 `origin`；推送 `main`、5 条成员分支与标签 `v0.1.0-framework`；此后按 `CONTRIBUTING.md` 的 PR 流程协作。**Supersedes: DL-012**（"不推送远程"）。
- **原因**：负责人提供仓库地址并明确授权推送；五名成员需要共享基线；本机 git-over-HTTPS 已恢复（此前 `git clone` 被 reset，现已实测可克隆）。
- **影响**：
  1. 仓库当前**可匿名读取（public）**，GitHub 账号 `Qtmenxia` 可见 → 与投稿双盲要求冲突（见 `docs/07_validity_and_ethics.md` §2.4）。
  2. 提交身份为中性的 `MSR2027 Research <research@msr2027.invalid>`，历史中无个人姓名/邮箱；仓库内容不含原始 44.4 GB 数据、不含 PDF 编译产物。
- **缓解**：投稿前将仓库设为 private，或改用 `anonymous.4open.science` 匿名镜像；论文正文/致谢不出现仓库 URL；若最终公开，需先检查提交历史与 README 是否含身份线索。
- **确认人**：M1（负责人授权）

---

## 待决提案（Open）

| ID | 提案 | 提出人 | 状态 |
|---|---|---|---|
| — | 暂无 | — | — |
