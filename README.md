# Where Do Agent Capabilities Belong?

**A Mining Study of Skill–Harness Responsibility Boundaries**
MSR 2027 Mining Challenge · 五人协作研究仓库 · `v0.1.0-framework`

> 本研究只回答一个问题：**现实中 Agent Skill 里写的那些"能力与责任"，有多少本应属于 Harness？**
> 它不是 Skill 选择算法研究，不是 Trace-to-Skill 生成研究，也不是 Harness 实现研究。

---

## 1. 一分钟了解

Agent Skill 是一个含 `SKILL.md` 的文件夹：自然语言指令 + 可选脚本与参考资料，由模型在运行时自行判断是否加载 [GitSkills]。Harness 是模型之外的运行时（循环、工具、上下文管理、安全控制、编排、扩展面），负责把模型接到世界上 [HarnessEng]。二者在职责上明显重叠：Skill 里可以写"必须先用 `--help` 读脚本"（本属上下文/工具契约）、"用 `scripts/with_server.py` 管理服务器生命周期"（本属执行控制）、"每次输出前做校验"（本属运行时不变式）。

**研究缺口**：已有工作分别研究 Harness 架构 [HarnessEng]、Skill harness 的参考架构 [HarnessingSkills]、把 Skill 编译成受控运行时 [SIGIL, FormalSkill, SkillVM]、Skill 效用评测 [SkillsBench]、Skill 演化 [HowSkillsEvolve]，但**没有人在真实 Skill 语料上系统测量"能力被放在哪一层、以什么证据强度放置、后果是什么"**。

**我们做的**：在 GitSkills（3,797,117 个 `SKILL.md`、1,877,981 条唯一内容、282,200 个仓库，2026-07 快照）上，用四类职责框架 + 四级证据等级，对 400 条唯一内容做人工多标签标注，并与 3 个开源 Harness 的源码子系统对照，量化 Skill–Harness 的职责交叉。

## 2. 关键事实（均已核验，出处见 `literature/`）

| 事实 | 值 | 来源 |
|---|---|---|
| MSR 2027 MC 页数限制 | 正文 4 页 + 参考文献 1 页，严格 | 官方 CFP |
| 模板 | `\documentclass[10pt,conference]{IEEEtran}`，禁止 `compsoc*` | 官方 CFP |
| 评审 | 双盲（double-anonymous） | 官方 CFP |
| 伦理要求 | 结论前必须有独立伦理章节 | 官方 CFP |
| 摘要截止 / 论文截止 | 2026-12-18 / 2026-12-23（AoE） | 官方 CFP |
| GitSkills 规模 | 3,797,117 files · 1,877,981 unique · 282,200 repos · 195,841 owners | Zenodo 21875637 |
| GitSkills DOI | `10.5281/zenodo.21875637`（v1.0.0，2026-08-10 发布，2026-07 采集） | Zenodo |
| 官方样例 | 29,786 files · 13,000 unique · 11,841 repos · 277 MB SQLite | gitskills-sample README |

## 3. 已冻结的研究口径（v1.0，2026-12-06）

- **RQ1（基础描述）**：现实 Skill 封装了哪些能力与职责？
- **RQ2（论文核心）**：Skill 中有多少职责涉及 Harness 原生能力？交叉在哪里？
- **RQ3（辅助解释）**：哪些因素与职责分配及潜在边界问题相关？

**四类职责**：`HN` Harness-native · `SK` Skill-native · `TL` Tool/Action · `PC` Project Context/Configuration。
**四级证据**：`MEN` Mention → `INS` Instruction → `MEC` Mechanism → `REQ` Requirement。
**辅助维度**（不扩展为新方向）：粒度、适用范围、实现形式、跨仓库复用、Description 质量。

详见 [`docs/01_research_questions.md`](docs/01_research_questions.md)、[`docs/03_conceptual_framework.md`](docs/03_conceptual_framework.md)、[`docs/04_annotation_codebook.md`](docs/04_annotation_codebook.md)。
修改以上任何一项，**必须**先在 [`docs/decision_log.md`](docs/decision_log.md) 记录并取得成员1 确认。

## 4. 目录结构

```text
msr2027-skill-harness-boundary/
├── README.md                 本文件：项目入口
├── AGENTS.md                 对 DSH / Coding Agent 的强制行为规范
├── CONTRIBUTING.md           五人 Git 工作流与提交规范
├── WORKSPACE_AUDIT.md        工作区审计（第一阶段交付）
├── LEADER_WORK_REPORT.md     负责人工作包总结报告
├── Makefile                  make paper / clean / check / test / figures
├── docs/                     研究规范（00–07）+ 决策日志 + 进度看板
├── literature/               文献矩阵、阅读笔记、master BibTeX
├── tasks/phase1|2|3/         三阶段任务书（含验收标准与阻塞）
├── data/raw|interim|processed/  数据分层；raw/pilot 存放小型真实样例
├── src/data_processing|annotation|analysis/  可复用代码（带测试）
├── scripts/                  数据获取、绘图、论文与仓库检查
├── results/tables|figures|reports/  所有实验结果统一落地
├── paper/                    IEEEtran 论文工程（main.tex + sections/ + build/）
└── logs/                     运行日志（不入库）
```

## 5. 快速开始

```powershell
# 0) 解释器（本机已安装 Anaconda）
$PY = "D:/anaconda/python.exe"

# 1) 依赖与测试
& $PY -m pip install -r requirements.txt
make PYTHON=$PY test

# 2) 生成论文插图（概念图，不含数据）
make PYTHON=$PY figures

# 3) 编译论文（MiKTeX 25.12 已验证）
make PYTHON=$PY paper

# 4) 论文 + 仓库全量检查（引用、页数、匿名、占位符、文件完整性）
make PYTHON=$PY check
```

产物：`paper/build/main.pdf`（正文 ≤4 页 + 参考文献 1 页）。

> 没有 `make` 的机器：可直接执行 `scripts/build_paper.ps1`（等价流程），或手动
> `cd paper; pdflatex -output-directory=build main.tex` → `bibtex build/main` → 再跑两次 `pdflatex`。

## 6. 五人分工与分支

| 成员 | 角色 | 工作分支 | 主责交付 |
|---|---|---|---|
| 成员1 | 研究负责人 | `member1/coordination` | RQ/框架/Codebook/文献/论文整合/裁决 |
| 成员2 | 数据工程 | `member2/data` | 数据下载、清洗、去重、关联、`analysis_units.csv` |
| 成员3 | Skill 内容分析 | `member3/annotation` | 抽样、标注、证据留存、RQ1 |
| 成员4 | Harness 源码研究 | `member4/harness` | 3 个 Harness 源码调查、职责对照、双人核验 |
| 成员5 | 统计分析 | `member5/analysis` | 复用/共现/重叠/统计检验/图表 |

接口契约见 [`docs/06_team_workflow.md`](docs/06_team_workflow.md) §3；每周进度填 [`docs/team_status.md`](docs/team_status.md)。

### 6.1 远程仓库

```bash
git clone https://github.com/Qtmenxia/MSR2027.git
cd MSR2027
git checkout member2/data        # 换成自己的分支
git fetch origin && git rebase origin/main
git push origin member2/data
```

- `origin` 已配置，`main` / 5 条成员分支 / 标签 `v0.1.0-framework` 均已推送（DL-015）。
- **注意**：仓库当前为 public，账号名可识别，与投稿双盲冲突。投稿前必须转 private 或改用 `anonymous.4open.science` 匿名镜像，且论文中不写仓库 URL（见 [`docs/07_validity_and_ethics.md`](docs/07_validity_and_ethics.md) §2.4）。

## 7. 当前状态（2026-12-06）

| 交付物 | 状态 |
|---|---|
| 工作区审计 | ✅ `WORKSPACE_AUDIT.md` |
| 统一仓库 + Git 工作流 | ✅ 初始化完成（`main` + 5 条成员分支） |
| 远程仓库推送 | ✅ `github.com/Qtmenxia/MSR2027`（public，投稿前需转 private/匿名镜像） |
| 项目文档 00–07 | ✅ 完成，v1.0 冻结 |
| 文献矩阵 + 7 篇核心笔记 + BibTeX | ✅ 逐条核验（arXiv API / Zenodo / ACM DOI） |
| Codebook v1.0（含 4 个真实正反例） | ✅ 先导可用；待 40 条先导标注后冻结 |
| IEEEtran 论文工程 | ✅ 可编译；结果章节为**显式占位**，未编造数据 |
| 五人任务书 + 进度看板 | ✅ |
| 实证数据与标注 | ⏳ 待成员2/3/4 执行（Phase 2） |
| 最终投稿稿 | ⏳ 占位符必须在 2026-12-22 前清零 |

**明确未完成**：真实统计结果、`analysis_units.csv`、400 条标注、Harness 子系统映射表。这些是 Phase 2/3 的产出，当前论文中一律以 `\tbd{}`（TBD）或 `% INTERNAL-TODO` 标注，`make check` 会统计并拒绝静默通过。

## 8. 不做什么（Non-goals）

1. 不做 Skill 选择/路由算法，也不提出新的 Skill 检索模型。
2. 不做 trace-to-skill 生成或 Skill 自动编写。
3. 不实现新的 Harness，不评测模型能力。
4. 不把 LLM 自动分类当最终结论；LLM 只允许用于**预标注**，且必须人工复核。
5. 不把相关性写成因果。
6. 不扩充 RQ；辅助维度只做描述性报告。

## 9. 文档索引

| 文档 | 内容 |
|---|---|
| [`docs/00_project_overview.md`](docs/00_project_overview.md) | 研究定位、范围、里程碑、风险 |
| [`docs/01_research_questions.md`](docs/01_research_questions.md) | RQ 冻结文本、操作化定义、指标 |
| [`docs/02_related_work.md`](docs/02_related_work.md) | 四条文献脉络与本研究差异 |
| [`docs/03_conceptual_framework.md`](docs/03_conceptual_framework.md) | 四类职责、四级证据、边界张力 |
| [`docs/04_annotation_codebook.md`](docs/04_annotation_codebook.md) | 标注规范 v1.0 + 真实正反例 |
| [`docs/05_data_protocol.md`](docs/05_data_protocol.md) | 数据获取、字段字典、筛选与抽样 |
| [`docs/06_team_workflow.md`](docs/06_team_workflow.md) | 分工、接口、评审、裁决 |
| [`docs/07_validity_and_ethics.md`](docs/07_validity_and_ethics.md) | 效度威胁与伦理/双盲/开源 |
| [`docs/decision_log.md`](docs/decision_log.md) | 决策记录（DL-001…） |
| [`docs/team_status.md`](docs/team_status.md) | 五人进度看板 |
| [`literature/README.md`](literature/README.md) | 文献管理与核验规则 |
| [`tasks/phase1/README.md`](tasks/phase1/README.md) | 阶段一任务书 |
| [`tasks/phase2/README.md`](tasks/phase2/README.md) | 阶段二任务书 |
| [`tasks/phase3/README.md`](tasks/phase3/README.md) | 阶段三任务书 |
| [`paper/main.tex`](paper/main.tex) | 论文主文件 |

## 10. 引用与数据声明

本仓库引用的每一条文献均可在 `literature/literature_matrix.csv` 的 `verification_status` 列追溯核验方式与核验日期。GitSkills 数据使用须引用：

```bibtex
@inproceedings{gitskills2027,
  author    = {Destefanis, Giuseppe and Graziotin, Daniel and Vaccargiu, Matteo and Ortu, Marco},
  title     = {GitSkills: A Dataset of Agent Skills on GitHub},
  booktitle = {Proceedings of the 24th International Conference on Mining Software Repositories (MSR '27)},
  year      = {2027}, publisher = {IEEE}, address = {Piscataway, NJ, USA},
  doi       = {10.48550/arXiv.2608.10906}
}
```

**匿名性**：本仓库在投稿前不得公开；论文与仓库均不得出现作者姓名、单位、致谢对象。详见 `docs/07_validity_and_ethics.md`。
