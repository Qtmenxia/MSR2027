# GitSkills: A Dataset of Agent Skills on GitHub

- **paper_id**：`gitskills2027`
- **作者**：Giuseppe Destefanis, Daniel Graziotin, Matteo Vaccargiu, Marco Ortu
- **年份 / venue**：2027 / MSR 2027 Mining Challenge（to appear）；DOI 10.48550/arXiv.2608.10906
- **数据集**：Zenodo DOI 10.5281/zenodo.21875637（v1.0.0，2026-08-10 发布；2026-07 采集）
- **官方页面**：https://arxiv.org/abs/2608.10906 · https://zenodo.org/records/21875637 · https://2027.msrconf.org/track/msr-2027-mining-challenge
- **核验**：Zenodo 数据集记录 + MSR 2027 CFP + 官方 BibTeX（2026-12-06）。**已读**数据集 README（schema 与描述统计）与 Zenodo 描述。

## 1. 研究问题

公共 GitHub 上 `SKILL.md` 的总体规模与构成是什么？能从中挖掘什么？

## 2. 核心方法

2026-07 只读采集：GitHub code search + REST/GraphQL + raw CDN；按文件大小分区绕过 code search 的 1,000 条上限；按内容哈希（git blob）分组去重，每组一个 representative 富化（正文、front matter、目录构成、仓库元数据、采样历史）；commit 作者用单向匿名码替换。

## 3. 主要结论（依据：Zenodo 记录与 README）

1. **3,797,117** 个 `SKILL.md`，来自 **282,200** 个仓库、**195,841** 个账号；**1,877,981** 条唯一内容。
2. **50.5%** 的文件是逐字复制品；**86.6%** 唯一内容有有效 front matter。
3. 位置：9.8% 在 `.claude/skills/` 规范路径，55.4% 在某 `skills/` 目录下，34.8% 在别处。
4. 附带 **7,264,865** 个 bundled 文件、**458,548** 份 commit 历史；四表 SQLite（artifacts / artifact_siblings / repos / mining_runs）。
5. 仓库语言分布：Python 71,801、TypeScript 67,104、JavaScript 23,938、Shell 19,780 等。

## 4. 与 Skill–Harness 边界的关系

- **唯一数据来源**：提供总体、字段与去重口径。
- 它只做描述统计与工具性发现（复用、位置、语言、front matter），**没有语义/职责标注**——这正是本研究的增量。
- 其字段（`has_scripts`、`sibling_count`、`body_chars`、`copy_count`）正好覆盖我们 RQ3 的部分自变量。

## 5. 已经解决的问题

- 首次记录该人群（此前无数据集）。
- 提供可复现的采集管线与匿名化方案。
- 给出复用（50.5%）、位置、语言、front matter 的基线统计。

## 6. 尚未解决的问题

- 内容的**职责语义**未标注（我们做）。
- 无运行时行为证据。
- 点快照；历史只沿当前路径；fork 与 <384 KB 的覆盖限制。

## 7. 可借鉴的定义、方法和指标

| 借鉴点 | 用法 |
|---|---|
| `SKILL.md` + front matter 定义 | `docs/03` §1 的 Skill 定义 |
| `file_sha` 去重 | 我们的分析单位（DL-004） |
| `has_scripts` / `sibling_count` / `body_chars` | RQ3 自变量 |
| `location_class` | RQ1/RQ3 分层变量 |
| 匿名化方案 | 伦理章节的数据来源说明 |
| 已知限制清单 | Threats to Validity 的 E1/E5 |
