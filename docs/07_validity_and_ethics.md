# 07 · 效度、伦理与开源（Validity, Ethics, Open Science）

- 文档状态：v1.0（2026-12-06）
- 用途：论文 §Ethics 与 §Threats to Validity 的写作底稿；投稿前逐条核对

## 1. 效度威胁（Threats to Validity）

### 1.1 构念效度（Construct Validity）

| 威胁 | 说明 | 缓解 | 论文中的写法 |
|---|---|---|---|
| **C1 分类是分析性构念，不是物理实体** | "HN" 与 "SK" 的边界依赖"谁必须保证"这一判据，不同研究者可能划在不同位置 | 判据写成可执行问句（`03` §2.5）；双人标注 + κ；公开 Codebook | "Our classes are analytical categories operationalized by enforcement locus, not ontological kinds." |
| **C2 证据等级含语义判断** | `INS` 与 `REQ` 的区分需要判断执行点 | 硬规则：`REQ` 必须在 notes 写"谁保证"，写不出降级（Codebook §4） | 报告 `REQ` 占比时同时报告裁决一致率 |
| **C3 静态文本 ≠ 运行时行为** | 文件里写了 `MEC` 不代表运行时真的调用；写了 `INS` 也不代表模型没做到 | 只用 `MEC` 表示"存在可执行机制"；明确不推断实际执行率 | "We measure declared mechanisms, not observed execution." |
| **C4 `description` 只是选择信号** | 好的 description 不等于好职责分配 | `description_quality` 只作辅助维度，不进入核心结论 | 放辅助分析表 |

### 1.2 内部效度（Internal Validity）

| 威胁 | 说明 | 缓解 |
|---|---|---|
| **I1 标注漂移** | 400 条跨 5 天，标准会漂移 | 固定顺序；每 50 条回看 5 条已标样本；Codebook 版本写进 `round` |
| **I2 知道假设导致确认偏差** | 标注者知道 RQ2 关注 HN，可能过度标 HN | 先读正文后看脚本；先导前 8 条校准；M4 独立双标 |
| **I3 Codebook 中途变更** | 变更后新旧标签不可比 | 变更必升版本 + 重标受影响样本 + 旧标签归档 `labels_archive/` |
| **I4 裁决偏向一方** | M1 裁决可能系统性偏向某类 | 裁决必须写理由，并在论文报告裁决前一致率 |
| **I5 数据管道中途变更** | 筛选规则变了，样本随之变 | 规则冻结（`05` §3.2）；变更走 DL + 重跑全链路 |

### 1.3 外部效度（External Validity）

| 威胁 | 说明 | 缓解 |
|---|---|---|
| **E1 GitHub-only** | 不覆盖企业内部 Skill、非公开分发 | 论文明确写 "public GitHub only; a lower bound" |
| **E2 Tier-S 抽样** | 用官方样例（13,000/1,877,981 ≈ 0.69% 唯一内容） | 分层抽样 + 报告加权敏感性；时间允许时用 Tier-F 复核 5% 随机子集 |
| **E3 英文/格式偏置** | 只筛 `frontmatter_valid=1`，可能排除非规范写法（含非英文 Skill） | 报告被排除比例；不把结论外推到"所有 Agent Skill" |
| **E4 时点偏置** | 2026-07 快照，格式仍在快速演化 | 明确标注快照月份；不写"当前" |
| **E5 复制品** | 50.5% 文件是复制品，可能让模板型职责被放大 | 以唯一内容为单位；RQ3 把 `copy_count` 作为自变量而非权重 |

### 1.4 结论效度（Conclusion Validity）

| 威胁 | 说明 | 缓解 |
|---|---|---|
| **K1 多重比较** | RQ3 有 8 个自变量 × 3 个因变量 | 同一 RQ 内 Holm 校正；报告效应量与 CI，不只报 p |
| **K2 小样本分层** | 24 层 × 400 条，部分层 n<10 | 分层结果只做描述；不做层内检验 |
| **K3 相关性误读为因果** | "有脚本的 Skill 更常涉及 HN" 不等于"加脚本导致职责下沉" | 统一用 "associated with"；Discussion 明确列出三种替代解释 |
| **K4 低 κ 导致结论不稳** | κ 未达标时比例估计不可信 | 预先声明降级路径（`00` §6 R2）；论文报告 κ 与 CI |

## 2. 伦理（Ethics）

### 2.1 数据来源与合法性

1. 数据为 **GitHub 公开仓库** 的公开文件，通过官方发布的 GitSkills 数据集获得（CC-BY-4.0，DOI 10.5281/zenodo.21875637）。
2. 采集由数据集作者完成，**本研究不重新爬取**、不访问私有仓库、不绕过任何访问控制。
3. 数据集已对 commit 作者做**单向匿名码**替换，邮件与真实姓名在 commit message 中被掩码；本研究**不尝试**去匿名化、不做作者画像。

### 2.2 隐私与敏感信息

| 风险 | 处理 |
|---|---|
| Skill 文本中可能含个人信息（示例数据、邮箱、路径） | 论文只引用 ≤3 句功能性片段；出现个人信息则删除并用 `[…]` 标注 |
| 仓库描述/commit 可能含身份线索 | 不引用 commit 内容；不报告仓库 owner |
| 项目路径可能暴露组织名 | 引用时用通用化路径（`<project>/...`） |
| 恶意/攻击性 Skill | 不做安全分析、不执行任何 Skill 脚本、不在论文中给出可复现的攻击步骤 |

### 2.3 引用与许可

1. 引用 Skill 原文时注明仓库 URL + 抓取日期 + 行号，且**只引用判定所需的片段**（≤200 字符），不做整节复制。
2. 不同 Skill 仓库许可证不同：论文与仓库中只引用短片段（合理引用），不分发完整文件；`data/raw/pilot/` 中的样例仅用于内部研究，**投稿前**复核其许可证（`data/raw/pilot/SOURCES.csv` 记录 `license_note`）。
3. 数据集引用按官方 BibTeX（见 `README.md` §10）。

### 2.4 双盲（Double-anonymous）

1. 论文**不得**出现作者姓名、单位、邮箱、致谢、基金号。
2. 自引一律第三人称；"our previous work" → "X et al. [n]"。
3. **当前状态（2026-12-06）**：代码已推送到 `https://github.com/Qtmenxia/MSR2027.git`，仓库为 public，GitHub 账号名可识别（DL-015）。提交身份已设为中性的 `MSR2027 Research`，历史中无个人姓名/邮箱，但这**不足以**满足双盲。
4. **投稿前必须**完成其一：
   - 将仓库设为 **private**（设置 → Danger Zone → Change visibility），或
   - 使用 `anonymous.4open.science` 生成匿名镜像，论文中只引用镜像；
   并在论文中**不出现**仓库 URL。
5. `make check` 会扫描正文的姓名/邮箱模式；提交前再人工核对 PDF 元数据（`pdfinfo` / PyMuPDF 读取 Author 字段）。
6. 若最终决定公开，公开前检查提交历史、README、`data/raw/pilot/SOURCES.csv` 是否含身份线索。

### 2.5 LLM 使用披露

- 若使用 LLM 做**预标注**：必须人工复核 100%，并在论文 Method 中披露"LLM-assisted pre-annotation, fully human-verified"。
- 若使用 LLM 辅助**写作**：遵守会议政策（MSR/IEEE 要求作者对全部内容负责）；本仓库要求所有论断由作者核验。
- **禁止**把 LLM 输出直接作为标签或结论（`AGENTS.md` 硬性禁止 #4）。

### 2.6 双重用途（Dual Use）

本研究会指出"Skill 里写了运行时无法保证的要求"（BT1/BT3）。这类发现可用于改进设计，也可能被误读为"这些 Skill 不安全"。论文措辞必须中性：描述**架构现象**，不做安全指控，不点名具体仓库为"有问题"。

### 2.7 伦理检查清单（投稿前逐项打勾）

- [ ] 论文有独立 Ethics 章节，且位于 Conclusion 之前（官方要求）
- [ ] 无作者身份信息（正文、致谢、PDF 元数据、仓库链接）
- [ ] 引用片段 ≤3 句且带出处
- [ ] 未报告任何仓库 owner / commit 作者
- [ ] 未执行任何 Skill 脚本
- [ ] 数据使用符合 CC-BY-4.0 与各仓库许可
- [ ] LLM 使用（如有）已披露
- [ ] 局限性（E1–E5）已写入 Threats

## 3. 开放科学（Open Science）

### 3.1 计划

| 产物 | 是否公开 | 方式 | 时点 |
|---|---|---|---|
| 分析代码（`src/`, `scripts/`） | 是 | 现有 GitHub 仓库 → 投稿前转 private，评审期用 `anonymous.4open.science` 镜像 | 投稿时匿名，接收后公开 |
| `analysis_units.csv`（派生，无 PII） | 是 | 同上 | 投稿时匿名 |
| 标注表（`labels_final.csv`） | 是 | 同上；不含原文长引用 | 接收后 |
| 原始 GitSkills DB | 否（指向官方 DOI） | 引用 Zenodo | 始终 |
| 论文 PDF | 按会议政策 | — | — |

### 3.2 可复现性要求

1. 固定随机种子（`20261206`）。
2. 记录数据版本（`gitskills-v1.0.0-2026-07`）+ DOI。
3. 每个结果表带 `.meta.json`（脚本、参数、时间、SHA-256）。
4. 提供 `make check` / `make test` 一键验证。
5. 论文 Method 中给出可复现命令（不写个人绝对路径）。

### 3.3 不公开的内容

- 原始 44.4 GB 数据库（体量与许可）；
- 任何可能识别作者或第三方的中间文件；
- 未脱敏的 commit 历史。

## 4. 与官方要求的对应

| 官方要求（MSR 2027 MC） | 本仓库对应 |
|---|---|
| 4 页正文 + 1 页参考文献 | `paper/` 页预算 + `make check` |
| IEEEtran 10pt conference，无 compsoc | `paper/main.tex` + `check_paper.py` |
| 双盲 | §2.4 + `check_paper.py` 扫描 |
| 独立伦理章节 | `paper/sections/07_ethics.tex` + 本文档 §2 |
| 说明数据版本/快照 | `docs/05_data_protocol.md` §1 + 论文 Method |
| 开放科学声明 | §3 |
