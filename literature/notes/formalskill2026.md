# Formal Skill: Programmable Runtime Skills for Efficient and Accurate LLM Agents

- **paper_id**：`formalskill2026`
- **作者**：Xi Zhang, Meijun Gao, Yuntian Zhao, Xinyu Tan, Yilun Yao, Feiyu Wang, Yanshu Wang, 等（arXiv 页面作者列表含 9 人）
- **年份 / venue**：2026 / arXiv:2605.19604（cs.AI）
- **官方页面**：https://arxiv.org/abs/2605.19604
- **核验**：arXiv Atom API 元数据 + 官方摘要（2026-12-06）。**未读全文**。

## 1. 研究问题

现有 skill 基本是"非形式化"的：Markdown 指令把过程写成自然语言长文；function calling / MCP / framework tools 只结构化单个动作，却把 **workflow state、policy enforcement、completion discipline** 留在 skill 之外。能否让"可复用能力"成为运行时可执行的抽象？

## 2. 核心方法

提出 **Formal Skill**：JSON metadata + action schemas + 可靠 Python executor + hook 治理的控制逻辑 + Formal Skill routing + skill-local runtime state。在开源事件驱动运行时 **FairyClaw** 中实现。在 **Harness-Bench** 上评测。

## 3. 主要结论（依据：官方摘要）

1. 把可复用过程从"重复的 prompt 文本"移入**可执行状态机与 hook 策略**，得到一个省 token 且可强制的控制面。
2. FairyClaw 在 Harness-Bench 上取得有竞争力的平均分，同时**显著更少 token**；在能体现 Formal Skill 作用的任务上尤其强。

## 4. 与 Skill–Harness 边界的关系

- 它把"workflow state / policy / completion discipline"明确**外移**出 skill——这正是我们 `HN-STATE`、`HN-EXEC`、`HN-EVID` 三个工程面的工程化答案。
- 我们的 `REQ` 等级可以看作"这类原语的需求侧证据"：一条 skill 若声明了它自己无法保证的不变量，就是在要求运行时提供 Formal Skill 式的能力。

## 5. 已经解决的问题

- 给出一种可落地的能力抽象（metadata + schema + executor + hooks + state）。
- 证明"运行时原生"的 skill 在效率与准确性上可以同时占优。
- 明确指认了三类被留在 skill 之外的职责。

## 6. 尚未解决的问题

- 单一运行时（FairyClaw）与单一 benchmark（Harness-Bench），外部效度有限。
- 不回答"现有生态里有多少 skill 已经隐含地需要这些原语"。
- 迁移成本、作者体验（vs prose）未量化。

## 7. 可借鉴的定义、方法和指标

| 借鉴点 | 用法 |
|---|---|
| workflow state / policy enforcement / completion discipline | `HN-STATE`/`HN-EXEC`/`HN-EVID` 的定义措辞 |
| "executable state machines and hook policies" | 讨论"机制化"的三种实现形式 |
| Harness-Bench | 后续工作的评测参照（本研究不跑模型） |
| token 效率 | 论证"职责下沉不等于成本上升" |
