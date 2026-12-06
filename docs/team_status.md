# 团队进度看板（Team Status）

- 更新规则：每人每 24 小时更新自己的行；**截止前 12 小时**每小时更新。
- 只填 5 项，不写长篇：已完成 / 正在进行 / 产出文件 / 问题 / 下一步。
- 阻塞项写在表格上方的"阻塞"区，解决后移入对应成员行。
- 最后更新：**2026-12-06 23:5x**（M1）
- 远程：`origin = https://github.com/Qtmenxia/MSR2027.git`，`main` + 5 条成员分支 + tag 已推送（DL-015）；仓库当前 public，投稿前须转 private/匿名镜像

## 阻塞

| ID | 阻塞内容 | 影响 | 责任 | 状态 |
|---|---|---|---|---|
| B-01 | GitSkills 官方样例 zip 需人工从 GitHub 页面下载（本机 `git clone` 被 reset） | M2 无法自动获取样例 DB | M2 | 待处理（12-07 前） |
| B-02 | RQ3 的 `repo_stars` / `repo_language` 在 Tier-S 样例中是否完整，待 M2 验证 | 若缺失，RQ3 降为描述性 | M2 | 待验证 |

## 状态表

### 成员1（研究负责人）· 分支 `member1/coordination`

| 项 | 内容 |
|---|---|
| 已完成 | 工作区审计；统一仓库与目录分层；docs 00–07、Codebook v1.0、决策日志 DL-001–014；7+2 篇文献逐条核验与笔记；IEEEtran 论文工程与编译；五人任务书；`make check` 工具链 |
| 正在进行 | 先导样本校准材料；论文 Related Work 与 Method 定稿 |
| 产出文件 | `WORKSPACE_AUDIT.md`、`docs/*`、`literature/*`、`paper/*`、`tasks/*`、`scripts/*` |
| 问题 | 无（等待 M2 数据、M3/M4 标注） |
| 下一步 | 12-08 主持前 8 条共同标注；12-09 冻结 Codebook v1.1；12-18 提交摘要 |

### 成员2（数据工程）· 分支 `member2/data`

| 项 | 内容 |
|---|---|
| 已完成 | —（任务书已就绪） |
| 正在进行 | — |
| 产出文件 | 待产出：`data/processed/analysis_units.csv`、`data/interim/exclusions.csv`、`results/reports/data_report.md` |
| 问题 | B-01 样例获取路径 |
| 下一步 | 12-07：获取样例 DB → 跑 `build_analysis_units.py` → Q1–Q8 自检 → 交 M3 |

### 成员3（Skill 内容分析）· 分支 `member3/annotation`

| 项 | 内容 |
|---|---|
| 已完成 | —（Codebook v1.0 与 4 个真实样例已就绪，见 `data/raw/pilot/`） |
| 正在进行 | — |
| 产出文件 | 待产出：`labels_long_annotation.csv`、`unit_meta_annotation.csv`、`results/reports/rq1_*.md` |
| 问题 | 等待 M2 的 40 条先导样本清单 |
| 下一步 | 12-08 与 M4 完成 40 条先导；12-09 前给出规则歧义清单 |

### 成员4（Harness 源码研究）· 分支 `member4/harness`

| 项 | 内容 |
|---|---|
| 已完成 | —（DL-007 已定 3 个开源 Harness） |
| 正在进行 | — |
| 产出文件 | 待产出：`data/interim/harness_subsystem_map.csv`、`results/reports/harness_case_studies.md`、80 条双标 |
| 问题 | Codex CLI / Gemini CLI / OpenCode 的版本需钉死（tag/commit） |
| 下一步 | 12-10 前完成 3 系统 × 6 工程面的源码定位；12-11–15 双标 |

### 成员5（统计分析）· 分支 `member5/analysis`

| 项 | 内容 |
|---|---|
| 已完成 | —（`src/analysis/` 已提供共现/占用的可复用函数与测试） |
| 正在进行 | — |
| 产出文件 | 待产出：`results/tables/rq1_*`、`rq2_*`、`rq3_*`、`results/figures/fig2*`、`results/reports/stats_report.md` |
| 问题 | 依赖最终标签表 `labels_final.csv` |
| 下一步 | 12-10 前搭好统计脚本骨架（用先导 40 条试跑）；12-18–20 出正式表 |

## 每日更新模板（复制到自己的行）

```text
已完成：
正在进行：
产出文件：
问题：
下一步：
```

## 里程碑对照

| 日期 | 里程碑 | 状态 |
|---|---|---|
| 12-06 | 仓库 + 文档 + 论文骨架 + 文献核验 | ✅ 完成 |
| 12-07 | 数据管道可运行 | ⏳ |
| 12-08 | 40 条先导标注 | ⏳ |
| 12-09 | Codebook v1.1 冻结 | ⏳ |
| 12-10 | Harness 源码调查完成 | ⏳ |
| 12-15 | 400 条主标注 + 80 条双标 | ⏳ |
| 12-16 | 一致性 + 裁决 | ⏳ |
| 12-18 | 摘要提交 | ⏳ |
| 12-20 | RQ 分析 + 图 | ⏳ |
| 12-22 | 论文定稿 + `make check` 全绿 | ⏳ |
| 12-23 | 论文提交 | ⏳ |
