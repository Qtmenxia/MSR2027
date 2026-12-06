# Phase 3 · 统计、写作与投稿（2026-12-16 → 12-23）

阶段目标：把标签变成**可追溯的统计结果**，再把结果压进 4 页 IEEEtran 论文。
主责：M5（统计）、M1（论文与整合）。验收：`make check` 全绿 + 人工通读 PDF。

> 铁律：论文中**任何一个数字**都必须来自 `results/tables/*.csv`，且该表带 `.meta.json`。

---

## T3-01 · 统计脚本骨架

- **负责人**：M5
- **目标**：先导 40 条即可跑通全链路
- **前置**：T2-05
- **操作**：实现 `src/analysis/` 的 `prevalence.py`（Wilson CI）、`cooccurrence.py`（共现矩阵 + Fisher）、`associations.py`（Spearman/Cramér's V/Holm）；用 40 条先导跑通
- **输入**：`labels_final` 的早期版本、`analysis_units.csv`
- **输出**：`src/analysis/*.py`（含测试）、`results/tables/_smoke_*.csv`
- **验收**：`make test` 通过；每个函数有 fixture 测试；输出列名与论文表头一致
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-05

## T3-02 · RQ1 分析

- **负责人**：M5
- **目标**：四类职责的技能级出现率 + 证据分布
- **前置**：T3-01、T2-10
- **操作**：计算 `P(class present)` 与 Wilson CI、标签级占比、证据等级分布、按 `location_class`/`has_scripts` 分层
- **输入**：`labels_final.csv`、`unit_meta_final.csv`、`analysis_units.csv`
- **输出**：`results/tables/rq1_prevalence.csv`、`rq1_evidence_mix.csv`、`rq1_strata.csv` + `.meta.json`
- **验收**：CI 已报告；分层结果不做层内检验（n 小）；表可一键重跑
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-10

## T3-03 · RQ2 分析（核心）

- **负责人**：M5（计算）/ M4（`native` 判定）/ M1（解读）
- **目标**：HN prevalence、HN share、leakage rate、shadow rate、交叉矩阵
- **前置**：T2-07、T2-10
- **操作**：
  1. 计算四个主指标 + CI；
  2. 建 `HN 子类 × 证据等级` 与 `HN 子类 × has_scripts` 列联表；
  3. 与 `harness_subsystem_map.csv` 对齐，把 `HN` 标签分为 `redundant`（Harness native）与 `compensatory`（partial/absent）；
  4. 取 20 条最富 HN 的 Skill 做定性表（附录/仓库，不占正文）
- **输入**：标签、映射表、`analysis_units.csv`
- **输出**：`results/tables/rq2_metrics.csv`、`rq2_intersection.csv`、`rq2_redundancy.csv` + `.meta.json`
- **验收**：每个指标有定义、分子分母、CI；`redundant + compensatory = 总数`（闭合）
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-07、T2-10

## T3-04 · RQ3 分析

- **负责人**：M5
- **目标**：8 个自变量 × 3 个因变量的关联
- **前置**：T3-01、T2-10
- **操作**：Spearman ρ + bootstrap CI；Fisher/χ² + Cramér's V；Cochran–Armitage；Holm 校正；仅在有把握时做 exploratory logistic
- **输入**：标签 + `analysis_units.csv`（含 `repo_stars`/`language`/`copy_count`）
- **输出**：`results/tables/rq3_associations.csv`、`rq3_tension.csv` + `.meta.json`
- **验收**：所有 p 值标注是否经 Holm 校正；无因果措辞；H3a–H3c 逐条给出"支持/不支持/不确定"
- **状态**：⏳ 待执行
- **阻塞**：依赖 T2-10

## T3-05 · 图表

- **负责人**：M5
- **目标**：3 张主图（框架图由 M1 的 `scripts/make_figures.py` 生成）
- **前置**：T3-02/03/04
- **操作**：`fig2` 职责分布（堆叠条形，含 CI 误差条）；`fig3` HN 子类 × 证据热图；`fig4` RQ3 森林图或散点。统一字体（IEEE 风格，≥7pt）、单栏宽度 3.4in、矢量 PDF
- **输入**：`results/tables/*.csv`
- **输出**：`results/figures/fig2_*.pdf` …；论文用副本 `paper/figures/`
- **验收**：无缺失字体、无溢出、图注含数据来源；每图在正文被引用
- **状态**：⏳ 待执行
- **阻塞**：依赖 T3-02/03/04

## T3-06 · 论文填数

- **负责人**：M1
- **目标**：把 `\tbd{}` 全部替换为真实数字，且每个数字可追溯
- **前置**：T3-02/03/04/05
- **操作**：按 `paper/sections/*.tex` 的 TODO 位置填数；每处加注释 `% src: results/tables/xxx.csv`；同步更新 Abstract
- **输入**：`results/tables/*.csv`、`results/figures/*`
- **输出**：`paper/sections/*.tex`、`paper/tables/*.tex`、`paper/main.tex`（Abstract）
- **验收**：`make check` 报告 `\tbd{}` 计数为 0；每个数字有 `% src:` 注释
- **状态**：⏳ 待执行
- **阻塞**：依赖 T3-05

## T3-07 · 压缩到 4 页 + 匿名检查

- **负责人**：M1
- **目标**：满足官方格式与双盲
- **前置**：T3-06
- **操作**：`make check` 看页数；超页优先删 Related Work 细节、Threats 冗余、Method 的重复定义；不改任何格式参数；检查 PDF 元数据、致谢、仓库链接
- **输入**：论文源
- **输出**：`paper/build/main.pdf`
- **验收**：正文 ≤4 页、参考文献 ≤1 页；无姓名/单位/邮箱；无 `compsoc`
- **状态**：⏳ 待执行
- **阻塞**：依赖 T3-06

## T3-08 · 投稿与归档

- **负责人**：M1
- **目标**：按时提交并留档
- **前置**：T3-07
- **操作**：HotCRP 提交（摘要 12-18 已先交）；保存提交版本 PDF 与源到 `logs/submission_2026-12-23/`；打 tag `v1.0-submission`
- **输入**：最终 PDF
- **输出**：提交记录、tag、`LEADER_WORK_REPORT.md` 更新
- **验收**：HotCRP 回执截图/编号记录在 `logs/`；tag 存在
- **状态**：⏳ 待执行
- **阻塞**：依赖 T3-07

---

## Phase 3 出口检查（12-23）

- [ ] `\tbd{}` = 0，且每个数字有 `% src:` 注释
- [ ] 正文 ≤4 页 + 参考文献 1 页
- [ ] 无作者身份信息（正文/致谢/PDF 元数据）
- [ ] 每个表/图在正文被引用
- [ ] `results/tables/*.meta.json` 齐全
- [ ] tag `v1.0-submission` 已打
