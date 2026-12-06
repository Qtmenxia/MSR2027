# literature/ · 文献管理与引用规则

## 1. 目录

```text
literature/
├── README.md                  本文件
├── literature_matrix.csv      一行一篇，15 字段（论文/仓库引用的唯一登记处）
├── references.bib             master BibTeX（= paper/references.bib 的超集）
└── notes/
    ├── harnesseng2026.md
    ├── harnessingskills2026.md
    ├── sigil2026.md
    ├── formalskill2026.md
    ├── skillvm2026.md
    ├── skillsbench2026.md
    ├── howskillsevolve2026.md
    ├── galster2026.md
    └── gitskills2027.md
```

## 2. 矩阵字段（15）

`paper_id` `title` `authors` `year` `venue` `doi` `arxiv_id` `official_url` `research_question` `method` `main_findings` `limitations` `relation_to_our_work` `verification_status`

- `paper_id` 是**唯一键**，同时作为 BibTeX 的 cite key（论文中 `\cite{paper_id}`）。
- `verification_status` 只允许两种：
  - `verified (<核验方式>, <YYYY-MM-DD>)` —— 至少一个官方页面（arXiv abs / DOI / 出版页 / Zenodo 记录）确认标题、作者、年份；
  - `unverified` —— **禁止**进入 `paper/references.bib`。

## 3. 核验方式（本轮实际使用）

| 来源 | 用法 | 例子 |
|---|---|---|
| arXiv Atom API | `https://export.arxiv.org/api/query?search_query=ti:"..."` 取标题/作者/年份/摘要 | 2609.00006、2606.20631、2605.19604、2602.12670、2611.04456、2602.14690 |
| Zenodo 记录页 | 标题、作者、DOI、发布日、摘要 | 21499104（SIGIL）、21875637（GitSkills） |
| ACM DOI / Semantic Scholar | DOI 与会议名 | 10.1145/3830418.3843874（Skill VM, SOSP '26） |
| 官方会议 CFP | 数据集引用格式、页数、模板 | 2027.msrconf.org |

**本轮结论**：任务书列出的 7 个"待核验入口"全部存在且元数据一致（其中 2 篇的正式标题/副标题比入口名更长，已按官方标题登记）。**没有**出现无法核验或疑似虚构的条目。

## 4. 笔记规范（每篇 7 项）

1. 研究问题
2. 核心方法
3. 主要结论
4. 与 Skill–Harness 边界的关系
5. 已经解决的问题
6. 尚未解决的问题
7. 本研究可以借鉴的定义、方法和指标

外加：**出处与核验**（URL + 核验日期 + 依据范围）。凡未读全文的，必须写"依据：官方摘要"或"依据：§X"，**不得**把摘要推断写成结论。

## 5. 引用纪律

1. 只有 `verified` 条目可进 `paper/references.bib`。
2. `paper/references.bib` 中**不得**存在正文未引用的条目（`make check` 检测孤立条目）。
3. 自引第三人称（本阶段无自引）。
4. 不得根据搜索摘要推测结论；不得生成不存在的 BibTeX。
5. 修改任何条目必须在 `docs/decision_log.md` 记录（若影响论文结论）。

## 6. 与其他文档的同步

- `docs/02_related_work.md` 的四条脉络与矩阵一一对应。
- `paper/sections/02_related_work.tex` 只引用矩阵中的条目。
- `literature/references.bib` 与 `paper/references.bib` 内容一致（后者可只含被引条目；当前 9 条全部被引）。
