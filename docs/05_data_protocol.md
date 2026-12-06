# 05 · 数据协议（Data Protocol）

- 文档状态：v1.0（2026-12-06）
- 主责：成员2；使用方：成员3（抽样/标注）、成员5（统计）
- 原则：**任何人不得手工修改派生数据**；所有表必须由 `src/` 脚本从固定版本数据重新生成。

## 1. 数据来源（唯一）

| 项 | 值 |
|---|---|
| 数据集 | GitSkills: A Dataset of Agent Skills on GitHub |
| 版本 | **v1.0.0**（Zenodo 发布于 2026-08-10；GitHub 采集于 **2026-07**） |
| DOI | `10.5281/zenodo.21875637` |
| 记录页 | https://zenodo.org/records/21875637 |
| 全量文件 | `agent_skills_release.db`（SQLite，44.4 GB，md5 `b058631fb1926efac6e82a4706646742`；数据集 README 记 41 GB，以 Zenodo 页为准并注明差异） |
| 官方样例 | `giuseppedestefanis/gitskills-sample`（29,786 files / 13,000 unique / 11,841 repos / 277 MB） |
| Parquet 镜像 | https://huggingface.co/datasets/mvaccargiu/gitskills |
| 论文 | arXiv:2608.10906（MSR '27） |

**两级策略（DL-011）**：

1. **Tier-S（默认，先导 + 主样本）**：官方样例库。13,000 条唯一内容足以支撑 400 条分层抽样；论文必须写明"基于官方 sample，覆盖 0.69% 的唯一内容"。
2. **Tier-F（可选，稳健性检验）**：全量 44.4 GB。只有在 Tier-S 结果完成且时间允许时才下载，用于验证抽样偏差。

> **获取方式限制**：只用 HTTPS 直链（Zenodo / Hugging Face / `raw.githubusercontent.com`）。本机实测 `git clone` 被 reset、GitHub REST API 403（见 `WORKSPACE_AUDIT.md` §4.1）。脚本必须校验 md5/SHA-256，失败即报错，**不得**静默回退到本地路径。

## 2. 表结构（官方四表，字段名不得改写）

### 2.1 `artifacts`（每次文件出现一行，3,797,117）

关键字段：

| 字段 | 用途 |
|---|---|
| `repo_full_name`, `path` | 主键；`path` 以 `/SKILL.md` 结尾 |
| `filename` | 大小写保留；严格筛选用 `= 'SKILL.md'` |
| `location_class` | `canonical`（`.claude/skills/<name>/SKILL.md`）/ `skills-dir` / `other` |
| `file_sha` | git blob 哈希 = 内容去重键 |
| `dedup_primary` | 1 = 该内容组的代表行（**只有代表行有 `content`**） |
| `content`, `content_fetched`, `content_sha_ok` | 正文与取回校验（`2` = 经 blob API 修复） |
| `frontmatter_valid`, `name`, `description`, `body_chars` | front matter 与正文长度 |
| `sibling_count`, `sibling_bytes`, `has_scripts`, `has_references` | 目录构成 |
| `composition_fetched`, `composition_truncated` | 目录列举完整性与截断标记 |
| `first_commit_at`, `last_commit_at`, `commit_count` | 文件当前路径的历史 |
| `first_commit_author`, `last_commit_author` | 单向匿名码 |
| `history_fetched` | 是否采样了历史 |

### 2.2 `artifact_siblings`（7,264,865 行）

`repo_full_name`, `artifact_path`（join `artifacts`）, `entry_name`, `entry_type`, `entry_size`, `entry_sha`, `content`（≤100 KB 文本）, `content_fetched`, `skipped_reason`（binary / oversize / 超列举上限）。

### 2.3 `repos`（282,200）

`full_name`, `owner`, `stars`, `forks`, `is_fork`, `language`, `license`, `description`, `created_at`, `pushed_at`。

### 2.4 `mining_runs`（7）

采集溯源：query、起止时间、结果数。

## 3. 从原始表到分析集

### 3.1 `analysis_units.csv`（唯一分析入口）

生成脚本：`src/data_processing/build_analysis_units.py`（由 `src/data_processing/gitskills_query.py` 提供 SQL）。

字段：

```text
unit_id            SK-0001（由 file_sha 前 10 位派生，稳定、可复核）
file_sha           git blob hash
repo_full_name     representative 所在仓库
path               representative 路径
name               解析出的 name
description        front matter description（原文）
body_chars
location_class
has_scripts  has_references  sibling_count  sibling_bytes
first_commit_at  last_commit_at  commit_count
copy_count         该 file_sha 的出现次数（跨仓库复制量）
repo_count         出现该内容的仓库数
repo_stars  repo_language  repo_license  repo_is_fork
in_sample          1 = 抽入标注样本
sample_stratum     location_class|has_scripts|copy_quartile
data_version       gitskills-v1.0.0-2026-07
generated_at       ISO-8601
script_sha         SHA-256 of generating script
```

### 3.2 筛选规则（必须逐条实现）

```sql
-- 分析单元 = 内容组的代表行，且满足"真实 Skill"的最低条件
WHERE a.dedup_primary = 1
  AND a.content IS NOT NULL AND length(a.content) > 0
  AND a.frontmatter_valid = 1          -- 排除坏 front matter 与符号链接（内容为路径）
  AND a.filename = 'SKILL.md'          -- 排除小写 skill.md 等历史同名文件
  AND a.composition_truncated = 0      -- 目录列举被截断的不可比
  AND a.body_chars >= 200              -- 排除空壳（阈值写入 DL-013）
```

排除统计必须落盘：`data/interim/exclusions.csv`（每步剩余行数 + 原因）。

**注意**：`filename` 的严格匹配会排除大小写变体；官方说明 `skill.md` 等历史文件会混入，故必须严格匹配。

### 3.3 去重口径

- **主分析单位**：`file_sha`（唯一内容）。三个 "copies" 概念必须区分：
  1. 文件出现（occurrence）：3,797,117；
  2. 唯一内容（unique content）：1,877,981；
  3. 分析单元（analysis unit）：经 §3.2 过滤后的唯一内容。
- 复制量 `copy_count` 只作为 RQ3 的自变量，**不改变**单位。
- 论文中所有 n 必须写清是哪一种计数（避免"3.8M skills"式含混）。

### 3.4 抽样（400 条）

| 项 | 设定 |
|---|---|
| 抽样框 | `analysis_units.csv` 全部行 |
| 分层 | `location_class`(3) × `has_scripts`(2) × `copy_count` 四分位(4) = 24 层 |
| 分配 | 按层比例分配，每层最少 6、最多 40；总数 400 |
| 随机种子 | `20261206`（M3/M4 共用，结果可复现） |
| 先导子集 | 从 `in_sample=1` 中再抽 40，同样按层比例 |
| 加权 | RQ1/RQ2 报告**未加权**比例 + 分层加权比例（敏感性分析） |

样本量依据：`n=400` 时，比例估计的最坏情况 95% CI 半宽 ≈ 4.9pp（`1.96·sqrt(0.25/400)`）。

SQL（参考实现，窗口函数分配）：

```sql
WITH base AS (
  SELECT *, NTILE(4) OVER (PARTITION BY location_class, has_scripts ORDER BY copy_count) AS copy_quartile
  FROM analysis_units
)
SELECT * FROM base
ORDER BY location_class, has_scripts, copy_quartile, unit_id;
```

### 3.5 数据版本与可追溯

每个产物表必须带：

```text
data_version   gitskills-v1.0.0-2026-07
generated_at
script_path + script_sha
row_count
table_sha256   （对 CSV 规范化后计算）
```

`results/tables/*.csv` 的表头注释或同名 `.meta.json` 必须记录上述五项；缺一不可进入论文。

## 4. 标注数据结构

见 `docs/04_annotation_codebook.md` §10（`labels_long_*.csv` 与 `unit_meta_*.csv`）。校验器：`src/annotation/label_schema.py`。

## 5. 数据质量检查（成员2 交付前必须全过）

| # | 检查 | 期望 |
|---|---|---|
| Q1 | 行数 | `analysis_units.csv` 行数 = 过滤后唯一内容数，且与 `exclusions.csv` 闭合 |
| Q2 | 唯一性 | `unit_id`、`file_sha` 均唯一 |
| Q3 | 主键完整性 | `repo_full_name + path` 唯一 |
| Q4 | 无空正文 | `body_chars >= 200` 全部成立 |
| Q5 | `copy_count` 一致 | `SUM(copy_count over unique) = 文件出现数`（在容差内） |
| Q6 | 抽样 | 400 行、24 层、种子可复现（重跑 SHA 一致） |
| Q7 | 编码 | UTF-8、无 BOM、LF 换行 |
| Q8 | 无 PII | 抽查 `description` / `name` 无邮箱、真实姓名 |

## 6. 存储与命名

```text
data/
├── raw/
│   ├── pilot/                     # 已入库（小型真实样例，见 SOURCES.csv）
│   └── gitskills/                 # 不入库：agent_skills_release.db / sample.db
├── interim/
│   ├── exclusions.csv             # 入库
│   ├── harness_subsystem_map.csv  # 成员4 产出，入库
│   └── *.parquet                  # 不入库
└── processed/
    ├── analysis_units.csv         # 入库（人工核验后）
    ├── labels_long_*.csv          # 入库
    ├── unit_meta_*.csv            # 入库
    └── excluded_units.csv         # 入库
```

## 7. 已知限制（必须在论文 Method/Threats 中写明）

1. GitHub code search 只索引默认分支、<384 KB 文件、活跃仓库、以及 star 高于父仓库的 fork → 数据集是**下界**。
2. 点快照（2026-07），不能反映演化；演化由 [HowSkillsEvolve] 另文研究。
3. 历史只沿**当前路径**；重命名会让 `first_commit_at` 失真。
4. 目录构成与历史只描述 representative 所在仓库；同内容的其他副本可能不同。
5. 少量符号链接的 `content` 是链接目标，不是指令（已被 `frontmatter_valid=1` 过滤，但仍需在排除表计数）。
6. Tier-S 样例覆盖 0.69% 唯一内容，外推需谨慎。

## 8. 获取清单（成员2 执行）

```bash
# 1) 全量（可选，44.4 GB）—— 仅在 Tier-F 时执行
curl -L -o data/raw/gitskills/agent_skills_release.db \
  "https://zenodo.org/records/21875637/files/agent_skills_release.db?download=1"
# 校验：md5 必须等于 b058631fb1926efac6e82a4706646742

# 2) 样例（Tier-S）—— 通过仓库页面手动下载 agent_skills_sample.zip
#    https://github.com/giuseppedestefanis/gitskills-sample
#    解压到 data/raw/gitskills/agent_skills_sample.db

# 3) 生成分析集
python src/data_processing/build_analysis_units.py \
  --db data/raw/gitskills/agent_skills_sample.db \
  --out data/processed/analysis_units.csv \
  --sample-size 400 --seed 20261206
```

> 脚本在缺少 DB 时必须以**非零退出码**报错并打印获取指引，禁止返回空表。
