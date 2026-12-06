# 论文精读提取 Rubric（Task 1 专用）

本 rubric 用于统一提取每篇论文的结构化信息，服务于 "Skill–Harness 职责边界" 相关工作对照。
**每个判断都必须附原文证据（直接引语 + 所在节/表/图位置），不要泛泛总结。**

## 元信息
- M1 论文标题、作者、发表 venue / 年份、可获取链接（arXiv id / DOI）
- M2 论文类型：架构/系统论文、基准评测、大规模实证、形式化方法、观点/综述

## 核心内容
- C1 研究问题 / 要解决的问题（原文表述）
- C2 核心方法 / 技术路线（简明）
- C3 主要发现 / 结论（原文要点 + 节位置）

## 职责定义与边界（本研究最关心）
- D1 该论文如何定义 **Skill**？把哪些职责归给 Skill？（原文引语 + 节位置）
- D2 该论文如何定义 **Harness**（或 runtime / execution environment / agent loop）？把哪些职责归给 Harness？（原文引语 + 节位置）
- D3 Skill 与 Harness 之间的**交互方式**：发现/加载/激活/编译/派发/hook 注入等，具体机制是什么？（原文引语 + 节位置）
- D4 **执行主体**：每类能力最终由谁执行？—— LLM/模型判断 vs 确定性代码 vs 外部 Tool/Action。论文是否显式区分？（原文引语 + 节位置）

## 运行时控制机制
- R1 论文涉及哪些运行时控制机制，分别落在 Skill 侧还是 Harness 侧：
  - Tool Dispatch / 工具调用编排
  - State / Checkpoint（状态与检查点）
  - Recovery / 重试与错误恢复
  - Permission / Sandbox（权限与沙箱）
  - Trace / Observability（轨迹与可观测）
  - Context / Memory（上下文与记忆）
  - Completion Verification（完成验证 / 不变量保证）
- 每项标注：①仅提及 ②要求 Agent 执行 ③提供实际脚本/代码实现 ④要求运行时保证某执行不变量（四选一或多）

## Capability Placement（重点核查）
- P1 论文是否**显式讨论** "某项能力应该放在哪里"——即 Harness-native / Skill-native / Tool/Action / Project Configuration 的归属选择？（是/否 + 原文引语 + 节位置）
- P2 论文是否讨论了 **Skill 与 Harness 之间的能力迁移 / 职责重分配**（例如把 prompt 里的流程编译进 harness、或反之）？（是/否 + 原文引语 + 节位置）
- P3 论文如何划分以下三对边界（若有讨论，给原文引语 + 节位置；若无，明确写"未讨论"）：
  - 确定性机制 vs 模型判断
  - 运行时职责 vs 任务流程
  - 通用能力 vs 项目专属能力

## 局限与未解决问题
- L1 论文**明确承认**的局限 / 未来工作 / 未解决问题（原文引语 + 节位置）
- L2 从本研究视角看，该论文**没有解决**的问题（分析性判断，注明是推导而非原文）

## 与本研究的关系
- O1 与本研究（在 GitSkills 上挖掘 Skill–Harness 职责边界与重叠）的**重叠部分**
- O2 该论文对本研究的**可引用要点**：给出最值得引用的 1-2 条原文引语 + 精确节/表/图位置，用于我们论文的 Related Work

## 输出格式要求
1. 先尝试获取论文全文（优先 arXiv HTML 版 `https://arxiv.org/html/<id>`，其次 PDF/作者主页）。若只能拿到摘要，明确标注"仅摘要可得"，L2 与 P 系列问题仍尽量基于摘要+可靠二手来源回答但注明证据等级。
2. 按上述 M/C/D/R/P/L/O 编号逐项输出；没有内容的项写"未提及"。
3. 所有引语用原文英文，附 `(Sec X.Y)` 或 `(Table/Fig N)` 位置标注。
4. 末尾用 3-5 句话给出该论文对本研究的整体定位：它属于哪一派、对 capability placement 问题贡献到什么程度。
