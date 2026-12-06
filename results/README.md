# results/ · 结果统一存放

| 目录 | 内容 | 命名 |
|---|---|---|
| `tables/` | 论文与报告用的统计表 | `rq1_prevalence.csv`、`rq2_metrics.csv`、`rq3_associations.csv` |
| `figures/` | 论文用图（矢量优先） | `fig2_class_distribution.pdf`、`fig3_hn_evidence_heatmap.pdf` |
| `reports/` | 数据报告、一致性报告、裁决记录、Harness 案例 | `data_report.md`、`interim_kappa.md`、`adjudication_2026-12-16.md` |

规则：

1. 每个 `tables/*.csv` 必须有一个同名 `.meta.json`：
   ```json
   {"data_version": "gitskills-v1.0.0-2026-07",
    "generated_at": "2026-12-19T10:00:00+08:00",
    "script_path": "src/analysis/rq2.py",
    "script_sha": "…",
    "rows": 6,
    "params": {"seed": 20261206},
    "table_sha256": "…"}
   ```
2. 论文中的每个数字都要在源文件中带 `% src: results/tables/<file>.csv` 注释。
3. 图必须由 `src/analysis/` 或 `scripts/` 的脚本生成，禁止手改。
4. 禁止只把结果发在聊天里而不落盘（`AGENTS.md` 硬性要求）。
