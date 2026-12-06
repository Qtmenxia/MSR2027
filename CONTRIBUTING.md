# CONTRIBUTING — 五人协作与 Git 工作流

本文件定义**所有成员**的操作规范。违反其中任何一条，负责人有权要求重做（rebase / 重开 PR）。

## 1. 分支模型

```text
main                              ← 始终可编译、可复现的"发布状态"
├── member1/coordination          ← 成员1：研究框架、文献、Codebook、论文整合
├── member2/data                  ← 成员2：数据工程
├── member3/annotation            ← 成员3：Skill 内容分析 / 标注
├── member4/harness               ← 成员4：Harness 源码研究
└── member5/analysis              ← 成员5：统计分析
```

规则：

1. **不得直接推 `main`**。所有改动经成员分支 → 合并请求（PR / MR）→ 至少 1 人 review → 合并。
2. 每个人只在自己分支上工作；跨分支改动先沟通。禁止 `git push --force` 到 `main`。
3. `main` 必须始终满足：`make test` 通过、`make check` 通过（或明确记录已知失败项）。
4. 合并前先 `git fetch && git rebase origin/main`（无远程时 `git rebase main`），保持线性历史。
5. 远程仓库为 `https://github.com/Qtmenxia/MSR2027.git`（`origin`），已推送 `main` 与 5 条成员分支（DL-015）。仍然**禁止** `git push --force` 到 `main`；成员分支的强制推送仅限本人分支且需先告知负责人。

6. 成员首次接入：

   ```powershell
   git clone https://github.com/Qtmenxia/MSR2027.git
   cd MSR2027
   git checkout member2/data      # 换成自己的分支
   ```

   推送前先 `git fetch origin && git rebase origin/main`，再 `git push origin <你的分支>`；合并仍走 PR（至少 1 人 review）。

7. 仓库当前为 **public**，账号名可识别。投稿前必须按 `docs/07_validity_and_ethics.md` §2.4 处理（转 private 或匿名镜像），**不得**在论文中写入仓库 URL。

## 2. 提交信息

格式：

```text
<type>(<scope>): <short imperative summary>

<body: why, what changed, what was verified>
```

允许的 `type`：`docs` `data` `analysis` `paper` `code` `fix` `chore` `test` `lit`。

示例：

```text
docs(codebook): freeze v1.0 after 40-skill pilot
data(units): add analysis_units.csv for GitSkills v1.0.0 (13,000 unique)
analysis(cooccur): add class co-occurrence table with Fisher exact test
paper(results): fill RQ1 prevalence table from results/tables/tab_rq1.csv
```

**禁止**用 "update"、"fix bug"、"wip" 作为唯一描述；禁止在提交信息中出现作者姓名/单位。

## 3. 提交前自检（Definition of Done）

- [ ] `make test` 通过（改了代码）。
- [ ] `make check` 通过（改了论文/文献/数据接口）。
- [ ] 新增数字都能追溯：`results/tables/*.csv` + 生成脚本 + 数据版本。
- [ ] 新增文献已核验并在 `literature/literature_matrix.csv` 登记。
- [ ] 没有提交大文件（`git status` 里没有 `*.db` / `*.parquet` / `*.zip`）。
- [ ] 没有留下 `TODO` / `TBD`（除论文框架的显式 `\tbd{}`，并已在任务书登记）。
- [ ] 更新了相关文档（改了接口就改 `docs/05_data_protocol.md`；改了规则就改 Codebook 版本 + 决策日志）。

## 4. 数据规则

1. **不提交原始数据**。全量 GitSkills（44.4 GB）只通过脚本下载到 `data/raw/`（该目录被 `.gitignore` 排除，`data/raw/pilot/` 小型样例除外）。
2. 数据获取只走 HTTPS 直链（Zenodo / Hugging Face / raw.githubusercontent.com），**不用** `git clone`、**不用** GitHub REST API（本机实测被阻断/限流）。
3. 任何派生数据必须由 `src/` 下脚本生成，并记录：数据版本（DOI + 快照月份）、脚本路径、命令、参数、生成时间、SHA-256。
4. `data/processed/` 只允许提交**人工核验过的小型表**：`analysis_units.csv`、`pilot_labels.csv`。
5. 大文件交换走 Zenodo / Figshare 私有链接或团队共享盘，并在 `docs/team_status.md` 登记位置与校验值。

## 5. 标注规则

1. 标注使用 `data/processed/labels_<annotator>.csv`，字段见 `docs/05_data_protocol.md` §4。
2. 每个标签必须带**原文证据**：`evidence_quote`（≤200 字符）+ `evidence_locator`（`SKILL.md#L12-L14` 或 `scripts/foo.py#L3`）。
3. 不确定的标签写 `undetermined` + `reason_code`，**不要**猜。
4. 修改 Codebook 必须：升版本 → 写 `docs/decision_log.md` → 说明是否重标。
5. 双人标注的分歧由成员1 裁决，裁决结果写入 `docs/decision_log.md` 与 `results/reports/adjudication_*.md`。

## 6. 评审（Review）清单

Reviewer 至少要检查：

1. 结论是否有数据/原文支撑，是否存在"摘要推断"。
2. 术语是否与 `docs/03_conceptual_framework.md` 一致（HN / SK / TL / PC，MEN / INS / MEC / REQ）。
3. 是否有未核验的引用或 DOI。
4. 论文是否仍满足 IEEEtran 4+1 页与双盲。
5. 代码是否有测试；数据接口是否与 `docs/05_data_protocol.md` 一致。

## 7. 目录所有权（避免互相覆盖）

| 路径 | 主责 | 其他人 |
|---|---|---|
| `docs/01,03,04,06` `literature/` `paper/` | 成员1 | 只读；提 issue/PR |
| `data/` `src/data_processing/` | 成员2 | 只读 |
| `data/processed/labels_*.csv` `src/annotation/` `results/reports/rq1_*` | 成员3 | 只读 |
| `harness/`（`results/reports/harness_*`、`data/interim/harness_*`） | 成员4 | 只读 |
| `src/analysis/` `results/tables/` `results/figures/` | 成员5 | 只读 |
| `docs/decision_log.md` `docs/team_status.md` | 全员追加 | 不删除他人条目 |

## 8. 冲突与升级

- 口径冲突 → 查 `docs/decision_log.md`；仍不明确 → 提交 `DL-xxx` 提案给成员1。
- 数据不一致 → 以 `analysis_units.csv` 的 `data_version` + SHA-256 为准，重新生成而非手工修补。
- 时间冲突（截止 2026-12-23）→ 优先保证 RQ2 的证据链完整；RQ3 可降级为描述性报告。
