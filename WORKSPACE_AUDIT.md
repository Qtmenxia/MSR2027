# WORKSPACE_AUDIT — MSR 2027 Skill–Harness Boundary

- 审计时间：2026-12-06 23:0x (Asia/Shanghai)
- 审计人：成员1（研究负责人），由 DSH 执行
- 审计范围：`F:\programs\MSR`（当前工作目录）及其直接同级目录、工具链、网络可达性

## 1. 结论先行

| 项目 | 结论 |
|---|---|
| 是否已存在本研究仓库 | **否**。工作区内没有任何 Git 仓库、研究文档、论文草稿或实验代码 |
| 是否存在多个候选根目录 | **否**。`F:\programs` 下只有 `MSR` 与本研究相关，其余 40 余个目录为无关项目 |
| 统一仓库位置 | **`F:\programs\MSR\msr2027-skill-harness-boundary\`**（新建，唯一） |
| 是否需要治理既有仓库 | 不需要。`git status` 在 `F:\programs\MSR` 报 `not a git repository` |
| 可复用资料 | 仅 8 份公开 Skill 原文 + 1 份 GitSkills 官方样例说明（见 §3） |
| LaTeX 工程可用性 | **可用**。MiKTeX 25.12 已安装，`IEEEtran.cls` 与 `IEEEtran.bst` 均可解析 |
| Python 环境 | `D:\anaconda\python.exe`（Python 3.13.5，pandas 2.2.3 / matplotlib 3.10.0 / pytest 8.3.4 / pypdf 6.10.2 / PyMuPDF 1.27.2） |

## 2. 工作区现状

审计开始时，`F:\programs\MSR` 的全部内容为：

```text
F:\programs\MSR\
├── .gitignore                 13 B   内容: *instruct*.md
├── DSH 执行instruct_MSR 2027 Skill–Harness 边界研究负责人工作包.md   20,226 B
└── .audit_tmp\                （本次审计为检查样例临时创建，已清理）
```

- `git status` → `fatal: not a git repository (or any of the parent directories): .git`
- 无 `README.md`、`docs/`、`paper/`、`data/`、`src/`、任何 `.bib` 或 `.tex` 文件。
- 无历史论文草稿、无文献 PDF、无实验脚本、无标注结果，因此不存在"覆盖已有研究资料"的风险。
- 现有 `.gitignore` 只有一条 `*instruct*.md`，作用是避免把本任务书提交进任何在本目录初始化的仓库。该文件保留原位，不移动、不删除、不修改；它在统一仓库之外，不属于仓库内容。

### 2.1 是否存在多个候选根目录

逐一排除了以下可能：

1. `F:\programs\MSR` 本身 —— 是"研究项目的父目录"，只含任务书与忽略规则，**不作为仓库根**（避免把任务书、临时文件与正式研究仓库混在一起）。
2. `F:\programs` 下 40 余个子目录 —— 按名称与内容筛查（`msr|skill|harness|boundary`），除 `MSR` 外无匹配；抽查 `HHR`、`HLRbench`、`VeriScope_1.0.0_Portable` 等均与 Agent Skill / Harness 无关。
3. 用户目录、`D:\` conda 目录 —— 只存放 Python 环境，无本研究代码。

因此**只创建一个仓库**：`F:\programs\MSR\msr2027-skill-harness-boundary\`，不建立任何并行的第二仓库。

### 2.2 清理说明

审计期间在 `F:\programs\MSR\.audit_tmp\` 下载了 8 份公开 `SKILL.md` 与 1 份 GitSkills 样例 README（合计 ≈119 KB），用于确认网络可达性并核验 Codebook 真实样例。审计结束后：真实样例移入仓库 `data/raw/pilot/` 并附来源清单，临时目录 `.audit_tmp` 删除。**未删除、未覆盖任何既有研究资料。**

## 3. 可复用内容

| 资料 | 来源（已核验可访问） | 用途 | 处理方式 |
|---|---|---|---|
| 8 份 `SKILL.md` 原文（pdf / docx / xlsx / pptx / mcp-builder / canvas-design / webapp-testing / skill-creator） | `https://raw.githubusercontent.com/anthropics/skills/main/skills/<name>/SKILL.md`（2026-12-06 抓取，SHA-256 前 16 位已记录于 `data/raw/pilot/SOURCES.csv`） | Codebook 正反例、先导标注素材、`src` 单元测试的真实输入 | 收入 `data/raw/pilot/`，作为**样例证据**而非统计样本 |
| GitSkills 官方样例说明（含四表 schema 与全量描述统计） | `https://raw.githubusercontent.com/giuseppedestefanis/gitskills-sample/main/README.md` | 数据协议、字段字典、抽样分层依据 | 收入 `data/raw/pilot/`，并据此撰写 `docs/05_data_protocol.md` |
| 已有 `.gitignore` | `F:\programs\MSR\.gitignore` | 防止任务书入库 | 保留原位；仓库内另建独立 `.gitignore` |

除上述内容外，**没有**可复用的既有研究代码、标注结果、文献库或论文草稿。所有文档、论文骨架、代码与文献条目均为本次新建。

## 4. 工具链核查

| 工具 | 路径 | 版本 | 状态 |
|---|---|---|---|
| Git | `git` | 2.50.1.windows.1 | 可用；`init.defaultBranch` 未配置，初始化时显式使用 `-b main` |
| MiKTeX / pdfTeX | `E:\software directory\MiKTex\miktex\bin\x64\pdflatex.exe` | MiKTeX-pdfTeX 4.23 (MiKTeX 25.12) | 可用 |
| latexmk | 同上目录 | 已安装 | 可用 |
| bibtex | 同上目录 | 已安装 | 可用 |
| IEEEtran.cls | `E:/software directory/MiKTex/tex/latex/ieeetran/IEEEtran.cls` | — | 已安装 |
| IEEEtran.bst | `E:/software directory/MiKTex/bibtex/bst/ieeetran/IEEEtran.bst` | — | 已安装 |
| cite / booktabs / amsmath / graphicx / url | MiKTeX | — | 全部可解析 |
| GNU Make | `E:\MinGW\bin\make.exe` | 4.4.1 (Windows32) | 可用 |
| Python | `D:\anaconda\python.exe` | 3.13.5 (Anaconda) | 可用；pandas / matplotlib / pytest / pypdf / PyMuPDF 齐备 |

说明：`python` 命令在 PATH 中指向 `C:\Python314\python.exe`，该解释器**未**验证具备 pandas/matplotlib。因此仓库内所有脚本与 Makefile 通过 `PYTHON` 变量显式指定解释器，本机使用 `D:/anaconda/python.exe`；不把任何个人绝对路径写入数据获取逻辑。

### 4.1 网络可达性（影响数据获取方式）

| 目标 | 结果 | 影响 |
|---|---|---|
| `https://raw.githubusercontent.com/...` | 200 OK | 可抓取公开 Skill 原文 |
| `https://2027.msrconf.org/...` | 200 OK | 已核验官方征稿要求 |
| `https://export.arxiv.org/api/query` | 200 OK | 可用官方 Atom API 核验文献元数据 |
| `https://zenodo.org/records/...` | 200 OK | 可核验数据集 DOI 与描述 |
| `https://api.github.com/...` | 403 rate limit | **禁止**依赖 GitHub REST API 做数据获取 |
| `git clone https://github.com/...` | `Connection was reset` | **禁止**用 `git clone` 获取数据；改用 HTTPS 直接下载 |
| `https://huggingface.co/datasets/mvaccargiu/gitskills` | 未在本机完整验证 | 成员2 需在首日验证 Parquet 镜像可用性 |

**协议要求**：数据获取脚本只使用 HTTPS 直链（Zenodo / Hugging Face / raw.githubusercontent.com），并校验 SHA-256；若某镜像不可达，记录到 `tasks/phase2/README.md` 的阻塞问题，不得静默改用本地路径。

## 5. 风险与注意事项

1. **时间极紧**：MSR 2027 Mining Challenge 摘要截止 **2026-12-18**、论文截止 **2026-12-23**（AoE），距审计日仅 17 天。任务排期因此按天而非按周设计（见 `docs/00_project_overview.md` §5）。
2. **数据集体量大**：GitSkills 全量 SQLite 为 44.4 GB（官方 README 记 41 GB），不可提交 Git、不可默认下载。仓库采用"官方样例（277 MB，13,000 条唯一内容）+ 按需全量"的两级策略。
3. **GitHub API 限流 / git 协议被阻断**：所有自动化必须走 HTTPS 直链，脚本要能失败重试并留下日志。
4. **LaTeX 字体**：首次编译若触发 MiKTeX 按需下载宏包，可能耗时；本机模板类与所需宏包已确认存在。
5. **匿名性**：本机 Git 身份为个人账号，**不得**推送到公开远程；论文与仓库中不出现作者姓名/单位。提交历史如需公开，必须按 `docs/07_validity_and_ethics.md` §4 处理。
6. **不得编造**：文献、数据规模、统计结果一律以官方页面为准；本轮已逐条核验 7 篇指定相关工作（见 `literature/literature_matrix.csv`），**未发现**无法核验的条目。

## 6. 审计后动作

1. 在 `F:\programs\MSR\msr2027-skill-harness-boundary\` 初始化唯一 Git 仓库（`main`）。
2. 建立 `docs/ literature/ tasks/ data/ src/ scripts/ results/ paper/ logs/` 分层。
3. 冻结 RQ 与 Codebook v1.0（先导样本 40 条）。
4. 建立 IEEEtran 论文工程并实际编译。
5. 建立五人分支与任务看板。
