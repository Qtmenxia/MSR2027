# AGENTS.md — 本仓库对 Coding Agent / DSH 的强制行为规范

本文件对整个仓库生效（root-level instructions）。任何 Agent（DSH、Claude Code、Codex、Copilot 等）在本仓库内执行任务前必须先阅读本文件、`README.md`，以及与任务直接相关的研究文档。

## 1. 开始任何工作之前

1. 读 `README.md` → 读 `docs/00_project_overview.md` → 读与你任务相关的 `docs/0X_*.md`。
2. 读 `docs/decision_log.md`：**已在决策日志中冻结的口径不得擅自修改**（RQ、四类职责、证据等级、样本筛选规则、统计方法）。
3. 读你要改动的文件的当前内容，再动手；不要凭记忆重写。
4. 若任务涉及 Git 操作，先读 `CONTRIBUTING.md`。

## 2. 硬性禁止

| # | 禁止事项 | 原因 |
|---|---|---|
| 1 | **编造**论文、作者、年份、会议、DOI、arXiv 号、BibTeX 条目 | 学术不端；一旦进入论文即不可挽回 |
| 2 | 根据搜索摘要/摘要页推断论文结论并写入 `literature/notes/` 或论文 | 结论必须有原文依据，笔记须标注"依据：摘要/正文 §X" |
| 3 | 编造统计数据、实验数字、图表数值 | 本研究尚未产生结果，任何具体数字都是伪造 |
| 4 | 把 LLM 自动分类结果当作最终标签或研究结论 | LLM 仅可用于预标注，必须人工复核并在日志留痕 |
| 5 | 未经确认删除、覆盖、移动他人文件或已冻结文档 | 协作安全 |
| 6 | 修改论文格式参数（页边距、字号、行距、标题间距）以规避 4 页限制 | 官方 CFP 明确可能 desk reject |
| 7 | 使用 ACM `acmart`、`compsoc`、`compsocconf` | 官方要求 IEEEtran conference |
| 8 | 在论文/仓库/提交信息中出现作者姓名、单位、邮箱、致谢 | 双盲评审 |
| 9 | 提交原始大文件（`*.db`、`*.parquet`、`*.zip`、>5 MB 数据） | 仓库不可用；全量数据 44.4 GB |
| 10 | 使用 `git clone` 或 GitHub REST API 获取数据 | 本机网络实测被阻断/限流（见 `WORKSPACE_AUDIT.md` §4.1） |
| 11 | 把 TODO、TBD、空占位符留在"投稿版"论文里 | 框架阶段允许，投稿前必须清零 |
| 12 | 在代码、文档、脚本中写入个人绝对路径（如 `D:\anaconda\...`、`C:\Users\...`） | 可复现性；本机路径只允许出现在说明性文字中 |

## 3. 必须做

1. **所有代码修改必须有对应的测试或验证**：`make test`（pytest）或 `make check`（论文/仓库检查）必须通过。
2. **论文中的每个数据结论必须可追溯**：数字 → `results/tables/*.csv` → `src/analysis/*.py` → `data/processed/analysis_units.csv` → 数据版本（GitSkills DOI + 快照月份）。
3. **新增/修改文献条目必须核验**：至少给出 DOI / arXiv / 官方出版页之一，并在 `literature/literature_matrix.csv` 登记 `verification_status` 与核验日期。
4. **新增/修改标注规则必须升版本**：`04_annotation_codebook.md` 顶部版本号 + `docs/decision_log.md` 记录；并评估是否需要重标已有样本。
5. **重要决策写日志**，不要只留在聊天记录里。
6. **改论文格式/页数**：先确认 `paper/` 仍使用 `\documentclass[10pt,conference]{IEEEtran}`，且 `make check` 报页数合规。
7. **引用的真实 Skill 片段须标注来源**：仓库 URL + 抓取日期 + `data/raw/pilot/SOURCES.csv` 中的对应行；引用不超过 3 句，避免整段复制。

## 4. 论文写作规则

- 结构固定为：Introduction → Related Work → Research Questions → Methodology → Results → Discussion → Ethics → Threats to Validity → Conclusion。
- 结果未产生时，只允许使用 `\tbd{}` 或 `% INTERNAL-TODO`，**不得**写任何具体数字。
- 相关性表述只能使用 "associated with" / "correlates with"，禁止 "causes" / "proves"。
- 自引一律第三人称。
- 每张表/图必须在正文被引用（`Table~\ref{}` / `Fig.~\ref{}`），并有 caption + 数据来源说明。

## 5. 冲突处理

若本文件与任务书、README 或某个 `docs/` 文档冲突：**以任务书为准 → 其次 `docs/decision_log.md` → 其次本文件**。发现冲突时不要自行裁决，向成员1 报告并记录到 `docs/decision_log.md`。
