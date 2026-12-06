# data/ · 数据分层

| 目录 | 内容 | 是否入库 | 说明 |
|---|---|---|---|
| `raw/` | 官方 GitSkills 数据库（44.4 GB / 样例 277 MB） | **否**（`*.db` 被 `.gitignore` 排除） | 只通过 `scripts/fetch_gitskills.py` 或手动下载获取 |
| `raw/pilot/` | 8 份公开 `SKILL.md` + GitSkills 官方样例 README | **是**（合计 ≈119 KB） | Codebook 的真实样例证据；来源见 `SOURCES.csv` |
| `interim/` | 排除统计、Harness 子系统映射（CSV 入库；parquet 不入库） | 部分 | 中间产物，可由脚本重建 |
| `processed/` | `analysis_units.csv`、`labels_*.csv`、`unit_meta_*.csv` | **是**（人工核验的小表） | 唯一分析入口 |

规则：

1. **不要**手工编辑 `processed/` 下的表；它们由 `src/` 脚本生成。
2. 每个产物表必须有同名 `.meta.json`（数据版本、脚本 SHA、行数、表 SHA-256）。
3. 数据版本固定为 `gitskills-v1.0.0-2026-07`（DOI 10.5281/zenodo.21875637）。
4. 获取方式与字段字典见 `docs/05_data_protocol.md`。

`raw/pilot/SOURCES.csv` 记录每份样例的 URL、抓取日期、字节数与 SHA-256；引用其中的片段时必须在 `docs/` 或论文中给出文件与行号。
