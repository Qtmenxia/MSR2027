# LEADER_WORK_REPORT — MSR 2027 Skill–Harness 边界研究负责人工作包

- 报告人：成员1（研究负责人）
- 执行者：DSH（Coding Agent）
- 日期：2026-12-06（Asia/Shanghai）
- 仓库：`F:\programs\MSR\msr2027-skill-harness-boundary\`
- 版本：`v0.1.0-framework`（Git tag）
- 结论：**负责人工作包 A–E 五组验收项全部满足**；实证数据、标注与统计结果按计划留待 Phase 2/3，论文中以显式 `\tbd{}` 占位，未编造任何数字。

---

## 1. 一句话总结

建立了五人可直接接入的统一研究仓库：唯一 Git 仓库（`main` + 5 条成员分支 + 10 次提交）、4 类职责/6 个 Harness 工程面/4 级证据的冻结框架、含 4 个真实 Skill 正反例的 Codebook、9 篇逐条核验的文献与 BibTeX、可在 MiKTeX 上实际编译的 IEEEtran 论文工程（**正文 4 页 + 参考文献 1 页**）、以及 3 阶段任务书 + 自动检查工具链（`make check` 0 error）。

---

## 2. 工作区审计结果

详见 [`WORKSPACE_AUDIT.md`](WORKSPACE_AUDIT.md)。要点：

| 检查项 | 结果 |
|---|---|
| 当前目录 | `F:\programs\MSR`（Windows 11，PowerShell 7） |
| Git 状态 | 审计时**无任何仓库**（`fatal: not a git repository`） |
| 既有研究资料 | 仅任务书 + 一条 `.gitignore`（`*instruct*.md`）；无文档/论文/代码/数据 |
| 多候选根目录 | 无。`F:\programs` 下 40 余目录中只有 `MSR` 相关 |
| 决定 | 新建**唯一**仓库 `msr2027-skill-harness-boundary`，父目录不动、任务书不移动 |
| LaTeX | MiKTeX 25.12，`IEEEtran.cls`/`IEEEtran.bst`/`cite`/`booktabs` 均已安装 |
| Python | `D:\anaconda\python.exe` 3.13.5（pandas 2.2.3 / matplotlib 3.10.0 / pytest 8.3.4 / pypdf 6.10.2 / PyMuPDF 1.27.2） |
| 网络限制 | `git clone` 被 reset；GitHub REST API 403；raw.githubusercontent / arXiv API / Zenodo 可访问 → 数据获取只走 HTTPS 直链 |

---

## 3. 仓库目录结构与规模

```text
msr2027-skill-harness-boundary/          84 个受控文件，0.7 MB（不含 .git）
├── README.md  AGENTS.md  CONTRIBUTING.md  WORKSPACE_AUDIT.md
├── LEADER_WORK_REPORT.md  Makefile  requirements.txt  pytest.ini
├── .gitignore  .gitattributes
├── docs/            10 个文件（00–07 + 决策日志 + 看板）
├── literature/      12 个文件（矩阵 + 9 篇笔记 + 2 份 BibTeX + README）
├── tasks/           3 个文件（phase1/2/3 任务书）
├── data/            13 个文件（README + 9 个样例 + 来源清单 + .gitkeep）
├── src/             9 个文件（data_processing / annotation / analysis）
├── tests/           3 个文件（30 个测试）
├── scripts/         6 个文件（图表、论文检查、仓库检查、清理、手动编译、数据获取）
├── results/         4 个文件（README + 三个目录占位）
├── paper/           14 个文件（main.tex + 9 sections + bib + 表 + 图 + build/）
└── logs/            1 个占位
```

代码量：Python 1,971 行；LaTeX 484 行（不含 build 产物）。

---

## 4. Git 初始化、提交与分支

- 初始化：`git init -b main`（**未**重复初始化任何既有仓库）
- 本地身份：`MSR2027 Research <research@msr2027.invalid>`（避免个人身份进入历史，符合双盲准备）
- 远程：`origin = https://github.com/Qtmenxia/MSR2027.git`；`main`、5 条成员分支、标签 `v0.1.0-framework` 已推送（DL-015）。此前 `git clone` 被 reset 的问题已消失，实测可从远程全新克隆并编译通过。

提交历史（`git log --oneline`，共 10 次）：

```text
4c4abb4 fix(figures): make Fig. 1 regeneration byte-identical
4015dfb chore(repo): keep pilot evidence byte-identical on checkout
5b5339e code(scripts): add paper, repository and data checks
2c0a32c code: add data, annotation and analysis modules with tests
b1016e3 paper: add IEEEtran 10pt conference project (4+1 pages)
8b87d0d docs(tasks): add phase 1-3 work packages and results layout
a81110d lit: add verified literature matrix, notes and master bib
550928a docs(research): freeze RQs, framework, codebook and protocols
0dc5368 docs: add workspace audit and repository governance
c0e4ab5 chore(repo): scaffold build entry points and ignore rules
```

分支（各自从 `main` 拉出，当前检出 `main`）：

```text
* main
  member1/coordination
  member2/data
  member3/annotation
  member4/harness
  member5/analysis
```

标签：`v0.1.0-framework`（annotated）。

`.gitattributes` 把 `data/raw/pilot/**` 标记为 `-text`，保证 Windows 检出后样例字节与 `SOURCES.csv` 中的 SHA-256 一致（已用 `git cat-file` 逐文件比对通过）。

---

## 5. 已创建的文档及其用途

| 文档 | 用途 | 关键内容 |
|---|---|---|
| `README.md` | 项目入口 | 一分钟概述、官方事实表、冻结口径、快速开始、角色表、状态表、非目标 |
| `AGENTS.md` | Agent 行为红线 | 12 条禁止（虚构/LLM 标签/格式篡改/匿名等）、7 条必须、冲突处理顺序 |
| `CONTRIBUTING.md` | 五人 Git 规范 | 分支模型、提交前缀、DoD、数据规则、标注规则、评审清单、目录所有权 |
| `WORKSPACE_AUDIT.md` | 第一阶段审计 | 环境、既有资料、候选根目录判定、工具链、网络限制、风险 |
| `docs/00_project_overview.md` | 研究定位 | 缺口表、目标/非目标、按天里程碑、风险与降级、质量门槛 |
| `docs/01_research_questions.md` | RQ 冻结 | 三问关系、操作化、预注册报告量、8 自变量/3 因变量、统计计划、不回答的问题 |
| `docs/02_related_work.md` | 文献脉络 | 四条脉络、每篇"与本研究的关系"、缺口一句话 |
| `docs/03_conceptual_framework.md` | 概念框架 | 3 个定义、4 类职责（判定顺序 PC→TL→HN→SK）、6 个 HN 工程面、4 级证据、4 个张力指标 BT1–BT4 |
| `docs/04_annotation_codebook.md` | 标注规范 v1.0 | 维度表、易混裁决、3 个负例 + 3 个正例（真实原文+行号）、无法判断处理、一致性阈值、CSV schema、自检清单 |
| `docs/05_data_protocol.md` | 数据协议 | GitSkills 四表字典、筛选 SQL、去重口径、400 条分层抽样、Q1–Q8 质检、已知限制、获取清单 |
| `docs/06_team_workflow.md` | 协作机制 | 分工表、依赖图、四类接口契约、交付验收、评审与裁决、节奏 |
| `docs/07_validity_and_ethics.md` | 效度与伦理 | 构念/内部/外部/结论四类威胁、数据与隐私、双盲、LLM 披露、开放科学计划 |
| `docs/decision_log.md` | 决策日志 | DL-001…DL-014（仓库位置、RQ、框架、单位、样本量、κ 阈值、Harness 选择、格式、统计、文献、数据版本、不推远程、200 字符阈值、不用 LLM 定标） |
| `docs/team_status.md` | 进度看板 | 5 人 × 5 项 + 阻塞 B-01/B-02 + 里程碑对照 |
| `literature/README.md` | 文献规则 | 15→14 字段说明、核验方式、笔记 7 项规范、引用纪律 |
| `tasks/phase{1,2,3}/README.md` | 任务书 | 每任务 10 字段（编号/负责人/目标/前置/操作/输入/输出/验收/状态/阻塞） |

---

## 6. 研究框架与 Codebook 状态

### 6.1 冻结口径（v1.0）

- **RQ1**（基础描述）现实 Skill 封装了哪些能力与职责
- **RQ2**（论文核心）多少职责涉及 Harness 原生能力、交叉在哪
- **RQ3**（辅助解释）哪些因素与职责分配及边界问题相关
- 四类：`HN` / `SK` / `TL` / `PC`，判据是 **enforcement locus（谁必须保证）**
- 六个 HN 工程面：`HN-CTX` `HN-EXEC` `HN-ORCH` `HN-TOOL` `HN-STATE` `HN-EVID`
- 四级证据：`MEN` → `INS` → `MEC` → `REQ`，附"取最强执行落点""MEN 不得单独支撑 HN""REQ 须写明执行点"三条硬规则
- 四个张力指标：`BT1` 只说不做、`BT2` 影子实现、`BT3` 不可执行不变式、`BT4` 环境硬编码
- 辅助维度：粒度 G1–G4、范围 S1–S4、实现形式 F1–F5、Description D0–D3、跨仓库复用（由 `copy_count` 得出）

### 6.2 Codebook 的真实样例（不是抽象定义）

| 类型 | Skill | 片段 | 标注结论 |
|---|---|---|---|
| 正例 A | `webapp-testing` L14 | "DO NOT read the source … pollute your context window" | `HN-CTX` + `INS`，BT1 |
| 正例 B | `webapp-testing` L11–L12 | "`scripts/with_server.py` - Manages server lifecycle" | `HN-EXEC` + `MEC`，BT2 |
| 正例 C | `xlsx` L23 / L44–46 | "Never ship while `recalc.py` reports `errors_found`" / "`errors_found` exits 0" | `HN-EVID` + `REQ`，BT3 |
| 负例 A | `mcp-builder` L31–32 | "Context Management: Agents benefit from concise tool descriptions" | 只是工具设计建议 → `TL` + `MEN`，**不是 HN** |
| 负例 B | `pdf` L171 | "Never use Unicode subscript…" | 输出约束 → `TL` + `INS`，**不是 REQ** |
| 负例 C | `xlsx` L16 | "…are preinstalled — do not run `pip install`" | 环境事实 → `PC` + `INS`，**不是 HN-EXEC** |

8 份样例原文存于 `data/raw/pilot/anthropics_skills/`，来源、字节数与 SHA-256 见 `data/raw/pilot/SOURCES.csv`。

### 6.3 状态

- **v1.0 已可用于先导标注**；40 条先导（前 8 条共同校准）后升 v1.1 并冻结，阈值：`class` κ ≥ 0.67、`evidence_level` 加权 κ ≥ 0.60、多标签 α ≥ 0.67。
- 变更流程：`DL` → 改版本号 → 记录 §9 → 评估重标。**尚未冻结 v1.1**（需先导数据），这是 Phase 2 的第一项出口条件。

---

## 7. 文献核验情况

核验日期 2026-12-06；方式：arXiv Atom API 元数据 + 官方摘要 / Zenodo 记录页 / ACM DOI。**任务书列出的 7 篇全部存在且元数据一致，未发现虚构条目**；另补充 2 篇直接相关文献。

| paper_id | 标题（官方） | 出处 | 核验方式 |
|---|---|---|---|
| `harnesseng2026` | Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems | arXiv:2609.00006 | arXiv API |
| `harnessingskills2026` | Harnessing Agent Skills: Architectural Patterns and a Reference Architecture… | arXiv:2606.20631 | arXiv API |
| `sigil2026` | SIGIL: Compiling Agent Skills into Typed Harnesses | Zenodo 10.5281/zenodo.21499104 | Zenodo 记录页 |
| `formalskill2026` | Formal Skill: Programmable Runtime Skills for Efficient and Accurate LLM Agents | arXiv:2605.19604 | arXiv API |
| `skillvm2026` | Skill VM: Write Once, Run Everywhere Efficiently | SOSP '26, 10.1145/3830418.3843874 | DOI / Semantic Scholar |
| `skillsbench2026` | SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks | arXiv:2602.12670 | arXiv API |
| `howskillsevolve2026` | How Agent Skills Evolve: A Large-Scale Empirical Study of Skills on GitHub | arXiv:2611.04456 | arXiv API |
| `galster2026`（补充） | Harness Engineering for Agentic AI Coding Tools: An Exploratory Study | arXiv:2602.14690 | arXiv API |
| `gitskills2027` | GitSkills: A Dataset of Agent Skills on GitHub | MSR '27 / 10.5281/zenodo.21875637 | Zenodo + 官方 CFP |

- 矩阵 14 字段全填，`verification_status` 全部为 `verified (...)`；`check_repo.py` 会拒绝任何非 verified 条目。
- 每篇笔记含 7 个规定字段 + "出处与核验"；未读全文者明确写"依据：官方摘要"。
- BibTeX 9 条与矩阵 `paper_id` 一一对应；`check_repo.py` 双向检查"引用↔条目"，无孤立条目、无未定义引用。

---

## 8. LaTeX 工程结构

```text
paper/
├── main.tex                 IEEEtran 10pt conference；无 compsoc；匿名作者块
├── references.bib           9 条，全部核验
├── sections/                01 intro … 09 conclusion（9 个文件）
├── tables/tab1_framework.tex 框架表（真实内容）
├── figures/fig1_framework.pdf/png  概念图（脚本生成，字节可复现）
└── build/                   编译产物（.gitignore 排除）
```

- 文档类：`\documentclass[10pt,conference]{IEEEtran}`；宏包仅 `cite/graphicx/booktabs/amsmath/url`。
- 页面预算：Intro 0.5 / Related 0.5 / RQ+Method 1.0 / Results 1.0 / Discussion 0.4 / Ethics+Threats+Conclusion 0.6。
- 结果章节：全部数字用 `\tbd{}`，共 **88 处占位**（`check_paper.py` 统计；`--strict` 下会失败，投稿前必须清零）。
- 表格：Table I 框架；Table II RQ1 流行率；Table III RQ2 分面统计。图为概念图（无数据）。

---

## 9. 编译命令与实际编译结果

环境：MiKTeX 25.12（`E:\software directory\MiKTex\miktex\bin\x64`），latexmk 可用。

```powershell
cd F:\programs\MSR\msr2027-skill-harness-boundary
$env:BIBINPUTS='..'
make PYTHON=D:/anaconda/python.exe check
```

实际输出（清理后从零编译）：

```text
cd paper && BIBINPUTS=".." latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex
Output written on ...\paper\build\main.pdf (5 pages, ...)
check_paper.py:
  WARN  PDF has 5 page(s)
  WARN  body ends on page 4
  WARN  6 embedded font(s) on page 1
  WARN  88 placeholder(s) remain: main.tex 7; 01 1; 04 1; 05 77; 09 2
  OK: 0 error(s), 4 warning(s)
check_repo.py:
  OK: 0 error(s), 0 warning(s)
```

逐项人工检查（打开 PDF 渲染页 1–5）：

| 检查项 | 结果 |
|---|---|
| 标题正常 | ✅ 3 行居中：`Where Do Agent Capabilities Belong?` / `A Mining Study of Skill–Harness` / `Responsibility Boundaries` |
| 字体/版式 | ✅ Times（NimbusRomNo9L）Type1 全部嵌入（6 个字体，无 `n/a`），双栏 IEEE 版式，未改边距/字号/行距 |
| 公式与表格溢出 | ✅ 三张表均在单栏内，无溢出；`\tbd` 列对齐正常 |
| 图片丢失 | ✅ 图 1 在 page 3 正常显示，PDF 矢量、文字清晰 |
| 引用 | ✅ 9 条全部被引，无 `[?]`、无 undefined；参考文献在 page 5 |
| 空白页 | ✅ 无 |
| 页数 | ✅ 正文结束于 **page 4**（`\label{endofbody}` 在 aux 中记录 `{4}`），总 **5 页** = 4 + 1 |
| 匿名 | ✅ 正文无姓名/单位/邮箱；PDF 元数据无 author；作者块为 `Anonymous Submission` |

> 说明：`make paper` 使用 latexmk + `BIBINPUTS=..`（bibtex 在 `build/` 中运行需能找回 `paper/references.bib`）。若机器无 latexmk，用 `make paper-manual`（`scripts/build_paper_manual.py`：pdflatex → bibtex → pdflatex ×2）。

---

## 10. 五人协作接口

| 接口 | 提供方 | 消费方 | 契约 |
|---|---|---|---|
| 数据 | M2 | 全体 | `data/processed/analysis_units.csv` + `.meta.json`（data_version / generated_at / script_sha / row_count / table_sha256） |
| 标注 | M3/M4 | M5 | `labels_long_<annotator>.csv` + `unit_meta_<annotator>.csv`（Codebook §10 schema，`label_schema.py` 校验）；M5 只用 `labels_final.csv` |
| Harness | M4 | M3/M5 | `data/interim/harness_subsystem_map.csv`（harness/version/subsystem/native_support/source_paths/evidence_snippet/verified_by） |
| 统计 | M5 | M1 | `results/tables/<rq>_*.csv` + 同名 `.meta.json`；论文只引用带 meta 的表 |
| 论文 | M1 | 全体 | `paper/` 结构固定；数字只能来自 `results/tables/`，且带 `% src:` 注释 |

防重复：抽样只在 M2 做一次（种子 20261206）；标注只在 M3/M4；统计只在 M5；口径变更只走 `decision_log.md`。

---

## 11. 验收清单对照（任务书 §7）

### A. 统一仓库
- [x] 唯一项目根目录（`WORKSPACE_AUDIT.md` §1 判定）
- [x] 初始化 Git 仓库（`git init -b main`，10 次提交）
- [x] `README.md` / `AGENTS.md` / `CONTRIBUTING.md` / `.gitignore`（+ `.gitattributes`）
- [x] `docs/ literature/ tasks/ data/ src/ scripts/ results/ paper/ logs/`
- [x] 五人分支与协作规范（5 条分支 + CONTRIBUTING）
- [x] 远程仓库 `github.com/Qtmenxia/MSR2027`（6 条分支 + tag 已推送，全新克隆可编译）
- [x] 原始数据与大文件不会被误提交（`.gitignore` 覆盖 `*.db/*.parquet/paper/build/`；`check_repo.py` 校验）

### B. 研究规范
- [x] 三个 RQ 统一并冻结（`docs/01`，DL-002）
- [x] 四类职责框架（`docs/03` §2，DL-003）
- [x] 证据等级（`docs/03` §4；MEN/INS/MEC/REQ）
- [x] 标注规范（`docs/04` v1.0，含真实正反例）
- [x] 五人分工（`docs/06` §1，`tasks/`）
- [x] 研究决策日志（`docs/decision_log.md` DL-001–014）

### C. 文献管理
- [x] 核心相关工作文献矩阵（9 行 × 14 字段）
- [x] 重要文献已核验（7 + 2，全部 `verified`）
- [x] BibTeX 来源可追溯（每条有官方 URL；矩阵与 bib 双向一致）
- [x] 无虚构文献/未核验结论（`check_repo.py` 强制）

### D. LaTeX 工程
- [x] IEEEtran 10pt conference（`check_paper.py` 校验）
- [x] `main.tex` + 9 个章节文件 + `references.bib`
- [x] `figures/` 与 `tables/`
- [x] `Makefile`（`paper` / `paper-manual` / `clean` / `check` / `test` / `figures`）
- [x] 编译工具检查完成（MiKTeX 25.12 实测）
- [x] 成功生成 PDF（5 页）
- [x] 页面、字体、引用、匿名检查完成（§9 表）

### E. 协作机制
- [x] 五名成员任务明确（phase1/2/3，每任务 10 字段）
- [x] 独立工作分支（5 条）
- [x] 数据接口统一（`analysis_units.csv` + meta）
- [x] 标注规范统一（Codebook v1.0 + 校验器）
- [x] 结果文件统一位置（`results/tables|figures|reports`）
- [x] 负责人可追踪进度（`docs/team_status.md` + 任务状态列）

---

## 12. 尚未完成事项及原因

| # | 未完成项 | 原因 | 计划 |
|---|---|---|---|
| 1 | `analysis_units.csv`（真实数据） | 官方样例 zip 需浏览器手动下载；本机 `git clone` 被 reset（B-01） | M2 于 12-07 下载后运行脚本（脚本与测试已就绪） |
| 2 | 400 条标注与 κ | 依赖样本清单与 Codebook v1.1 | M3/M4 于 12-08–12-15 完成 |
| 3 | `harness_subsystem_map.csv`（3×6） | 依赖 M4 源码调查 | 12-10 前完成 |
| 4 | RQ1–RQ3 统计结果 | 依赖 1–3 | M5 于 12-18–12-20 |
| 5 | 论文 88 处 `\tbd{}` | **故意保留**，禁止编造 | 12-21–12-22 填数并清零；`make check --strict` 把关 |
| 6 | Codebook v1.1 冻结 | 需先导反馈 | 12-09 |
| 7 | 匿名镜像 / 仓库可见性 | 远程已推送，但仓库为 public（账号名可识别），与双盲冲突（DL-015） | 投稿前转 private 或建 `anonymous.4open.science` 镜像，按 `docs/07` §2.4 执行 |
| 8 | Tier-F（44.4 GB）稳健性检验 | 时间与磁盘成本 | 仅在 Tier-S 分析完成后视时间决定 |

> 任务书 §5.7 明确"缺 LaTeX 时不得假装编译通过"。本机 LaTeX 可用，**PDF 为真实编译产物**；但论文内容仍是框架，**没有任何实证数字**，这一点在论文内以 `\tbd` 显式标注，而非用假数据填充。

---

## 13. 下一阶段五名成员启动指引（12-07 起）

**所有人先做（30 分钟）**

```powershell
cd F:\programs\MSR\msr2027-skill-harness-boundary
git checkout -b <你的分支>        # 已存在同名分支则直接 checkout
$PY = "D:/anaconda/python.exe"
& $PY -m pytest -q                # 应 30 passed
make PYTHON=$PY check             # 应 0 error
```

**M2（12-07）**：下载样例 DB → `python src/data_processing/build_analysis_units.py --db ... --out data/processed/analysis_units.csv --sample-size 400 --seed 20261206` → 跑 `docs/05` §5 的 Q1–Q8 → 写 `results/reports/data_report.md`（含三种 n 的计数与排除闭合表）→ 交 40 条先导清单给 M3。

**M3（12-08）**：读 `docs/04` 全部，尤其 §2.2 三个负例；完成 40 条先导（前 8 条与 M4、M1 共同校准）→ 输出 `labels_long_annotation.csv` / `unit_meta_annotation.csv` → 用 `python -m src.annotation.label_schema <csv> --kind label` 自检。

**M4（12-08 / 12-10）**：参与 40 条先导双标；钉死 3 个 Harness 的 tag/commit，按 6 个工程面填 `harness_subsystem_map.csv`，每个 `native` 判定必须有源码路径 + ≤200 字符证据。

**M5（12-10 起）**：用先导 40 条跑通 `src/analysis/` 全链路（`prevalence` / `cooccurrence`），把表头定成论文表头；12-18 起出正式表与 3 张图。

**M1（12-09 起）**：汇总先导分歧 → Codebook v1.1 冻结（DL-015+）→ 主持裁决 → 12-21 起填数、压页、匿名检查 → 12-23 投稿。

---

## 14. 风险提示（短期）

1. **17 天工期**：任何里程碑延误 >12 小时即启动降级（`docs/00` §6：400→200 条、RQ3 降为描述性）。
2. **样例数据代表性**：若只能用官方样例（0.69% 唯一内容），论文必须如实写"基于官方 sample"，并做分层加权敏感性分析。
3. **κ 风险**：若 `class` κ < 0.60，改为"HN vs 非 HN"二分类 + 证据等级序数一致性，结论降级为 exploratory。
4. **页数**：当前 4 页正文刚好用满，任何新增内容都要先删等量内容；不得动格式参数。

---

## 15. 复现命令（完整）

```powershell
cd F:\programs\MSR\msr2027-skill-harness-boundary
$PY = "D:/anaconda/python.exe"

& $PY -m pip install -r requirements.txt   # 已装可跳过
& $PY -m pytest -q                          # 30 passed
make PYTHON=$PY figures                     # 生成 fig1（字节可复现）
make PYTHON=$PY paper                       # latexmk 编译
make PYTHON=$PY check                       # 论文 + 仓库检查
make PYTHON=$PY clean                       # 清理
```

关键产物：`paper/build/main.pdf`（5 页）、`paper/figures/fig1_framework.pdf`、`docs/*`、`literature/*`、`tasks/*`。
