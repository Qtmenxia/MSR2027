# 00 · 项目总览（Project Overview）

- 文档状态：**v1.0 · 冻结**（2026-12-06）
- 维护人：成员1
- 对应投稿：MSR 2027 Mining Challenge（Short Paper，IEEE Xplore）

## 1. 一句话

用真实 Skill 语料 + Harness 源码对照，测量 **Agent 能力被放在了哪一层**（Harness / Skill / Tool / Project），以及这种分配在证据强度上是否站得住。

## 2. 背景：一个具体的架构问题

Agent Skill 的形态极简：一个目录 + 一个带 YAML front matter 的 `SKILL.md`，可选脚本与参考资料；模型在运行时根据 `description` 自行判断是否加载。GitSkills 在 2026-07 采集到 3,797,117 个 `SKILL.md`、1,877,981 条唯一内容、282,200 个仓库，其中 50.5% 的文件是逐字复制品。这说明 Skill 已经成为一种**真实的、可大规模挖掘的软件制品**，而不是 demo。

Harness 是模型之外的运行时：循环、工具调用、上下文管理、安全控制、编排、扩展面。Harness Engineering 的源码研究把 11 个生产级 coding harness 拆成七个子系统，并发现 `SKILL.md` 在采用度上超过 MCP（9/11 vs 8/11）。也就是说：**Skill 已经成为 Harness 的一等扩展面**。

于是出现一个没人系统测量过的架构问题：

> 当 Skill 用自然语言写下"先跑 `--help`，不要读源码，否则污染上下文"、
> "用 `scripts/with_server.py` 管理服务器生命周期"、
> "`recalc.py` 报 `errors_found` 时绝不允许交付"，
> 它实际上是在**重新实现 Harness 的上下文管理、进程编排和验证门禁**。
> 这些职责该由谁承担？现实中的 Skill 是怎么分配的？分配得好不好？

## 3. 研究缺口（Gap）

| 已有工作 | 已解决 | 未解决（本研究的入口） |
|---|---|---|
| Harness Engineering [HarnessEng] | Harness 的子系统解剖、29 个设计模式、11 个系统的横截面 | 只看 Harness 源码，**不看** Skill 侧写了什么 |
| Harnessing Agent Skills [HarnessingSkills] | Skill harnessing 的 10 个模式 + 四层参考架构 | 架构是**规范性**的（should），没有测量真实语料的**实然**分布 |
| SIGIL / Formal Skill / Skill VM [SIGIL, FormalSkill, SkillVM] | 把 prose skill 编译成受控运行时，证明"机制化"能提升合规率 | 关注"如何编译"，不回答"现实中多少职责本来就该被编译走" |
| SkillsBench [SkillsBench] | 87 任务、18 配置的配对评测，Skill 带来 +16.6pp | 只测**效用**，不测**职责归属** |
| How Agent Skills Evolve [HowSkillsEvolve] | 84,200 skills / 750,898 commits 的演化分类 | 演化动机分类里没有"职责边界"这一维度 |
| GitSkills [GitSkills] | 提供了总体 | 只做描述统计，未做职责语义标注 |

**缺口一句话**：现有文献要么规定"应该怎么分层"，要么测量"有没有用"，**没有人测量现实中能力实际被放在哪一层、以什么证据强度放置**。

## 4. 目标与非目标

### 4.1 目标（可验收）

1. **O1**：给出 400 条真实 Skill 的四类职责分布（RQ1），带 95% 置信区间。
2. **O2**：量化 Harness-native 职责在 Skill 中的占比、证据等级构成与交叉位置（RQ2），并与 3 个 Harness 的源码子系统对照。
3. **O3**：检验 8 个 Skill 特征与职责分配/边界张力之间的关联（RQ3，仅关联，不做因果）。
4. **O4**：产出一个可复用的 **Codebook v1.0 + 标注数据集 + 分析脚本**，供后续研究复用。

### 4.2 非目标（写进论文的 Scope 段）

- 不提出 Skill 选择/路由算法；
- 不做 trace-to-skill 生成；
- 不实现新 Harness、不评测模型；
- 不声称因果；
- 不把 LLM 预标注当作最终标签；
- 不扩展到 5 个以上 RQ，不把辅助维度升格为核心贡献。

## 5. 里程碑（按天，因为只有 17 天）

| 日期 | 里程碑 | 负责人 | 出口条件 |
|---|---|---|---|
| 12-06 | 仓库 + 文档 + 论文骨架 + 文献核验 | M1 | `make check` 通过 |
| 12-07 | 数据管道可运行（样例库 13,000 条） | M2 | `analysis_units.csv` 生成 |
| 12-08 | 40 条先导标注（双人） | M3 + M4 | κ 报告 |
| 12-09 | Codebook v1.1 修订 → **冻结 v1.0-final** | M1 | 决策日志 DL-006 更新 |
| 12-10 | Harness 源码调查：3 系统 × 6 子系统 | M4 | `harness_subsystem_map.csv` |
| 12-11 ~ 12-15 | 主样本 400 条标注（M3 全量；M4 抽 20%） | M3 + M4 | `labels_*.csv` |
| 12-16 | 一致性 + 裁决完成 | M1 | 最终标签表 |
| 12-18 | **摘要截止**（AoE） | M1 | HotCRP 摘要提交 |
| 12-18 ~ 12-20 | RQ1/RQ2/RQ3 分析 + 图表 | M5 | `results/tables/*.csv` |
| 12-21 ~ 12-22 | 论文填数、压缩到 4 页、匿名检查 | M1 | `make check` 全绿 |
| 12-23 | **论文截止**（AoE） | M1 | PDF 提交 |

> 缓冲只有 1 天。任何里程碑延误 > 12 小时，立即触发降级方案（见 §6 R3）。

## 6. 风险与降级方案

| ID | 风险 | 概率 | 影响 | 降级方案 |
|---|---|---|---|---|
| R1 | 全量 44.4 GB 数据下载失败/太慢 | 中 | 无法抽样 | 用官方 277 MB 样例（13,000 唯一内容）——**样本量足够支撑 400 条标注**，论文明确写"基于官方 sample，覆盖 0.69% 唯一内容" |
| R2 | 标注一致性 κ < 0.60 | 中 | RQ1/RQ2 不可信 | 缩到 2 类（HN vs 非 HN）+ 证据等级，报告 ordinal α；论文降级为"初步证据" |
| R3 | 400 条标注做不完 | 中 | 结果缺失 | 降到 200 条（CI ±6.9pp），RQ3 改为纯描述；预注册降级写入 DL |
| R4 | Harness 源码不可得（闭源） | 低 | 无对照 | 只用 3 个开源 Harness（见 DL-007），Claude Code 仅作文本对照 |
| R5 | LaTeX 环境故障 | 低 | 无 PDF | 已实测 MiKTeX 可用；备用 `make paper-manual` |
| R6 | 页数超 4 页 | 中 | desk reject | 预算表已按 4.0 页分配；超页优先删 Related Work 细节与 Threats 冗余 |

## 7. 质量门槛（Quality Gates）

1. **G1 可追溯**：论文每个数字 → `results/tables/*.csv` → `src/analysis/*.py` → `data/processed/analysis_units.csv`（含 `data_version` + SHA-256）。
2. **G2 双人标注**：先导 100%、主样本 ≥20% 双标；分歧全部裁决并留证。
3. **G3 引用可核验**：`literature/literature_matrix.csv` 中 `verification_status` 为 `verified` 才允许进 `paper/references.bib`。
4. **G4 匿名**：`make check` 检查论文与仓库无姓名/单位/邮箱。
5. **G5 格式**：IEEEtran 10pt conference、4 页正文 + 1 页参考文献、无 `compsoc*`。
6. **G6 不编造**：`make check` 统计 `\tbd{}` 数量；投稿前必须为 0。

## 8. 治理

- 口径变更：`docs/decision_log.md`（DL-xxx），成员1 确认。
- 进度：`docs/team_status.md`，每人每 24 小时更新一次（截止前 12 小时一次）。
- 分歧裁决：成员1；涉及标注的裁决必须留 `results/reports/adjudication_*.md`。
- 对外沟通：本阶段不推送任何远程仓库、不公开数据。

## 9. 交付物清单

| # | 交付物 | 位置 | 验收 |
|---|---|---|---|
| 1 | 统一仓库 + 规范 | 根目录 | `README/AGENTS/CONTRIBUTING/.gitignore` |
| 2 | 研究文档 00–07 | `docs/` | 全部存在且含实质内容 |
| 3 | 文献矩阵 + 笔记 + BibTeX | `literature/` | 7 篇核心全部 `verified` |
| 4 | Codebook v1.0 | `docs/04_annotation_codebook.md` | 含 ≥4 个真实正反例 |
| 5 | 论文工程 | `paper/` | `make paper` 产出 PDF |
| 6 | 分析数据集 + 标签 | `data/processed/` | 字段符合 `05_data_protocol.md` |
| 7 | 统计表 + 图 | `results/` | 每表有生成脚本 |
| 8 | 任务书 + 看板 | `tasks/`, `docs/team_status.md` | 每人有任务编号与验收标准 |
