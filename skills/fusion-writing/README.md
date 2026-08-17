# `fusion-writing` 技能

[English](README_EN.md)

`fusion-writing` 用于根据作者提供的 claims、图表、结果、笔记或中文草稿，起草或重建聚变领域（磁约束/惯性约束、托卡马克/仿星器/球马克、诊断、模拟、材料与工程）手稿章节，并准备首次投稿材料包。

## 适合用它做什么

- 构建标题、摘要、引言、结果叙事、讨论、结论或 significance paragraph。
- 根据图表和数据组织 claim-evidence 叙事。
- 将中文研究笔记（放电日志、实验记录）转成英文手稿段落。
- 为 Introduction 建立背景、缺口、问题和贡献链。
- 对 Results 或 Discussion 做章节级重排，而不是只做句子润色。
- 按论文类型注入聚变专用规范：实验（装置描述、放电选取、可重复性）、模拟（模型方程、网格收敛、基准验证）、诊断（系统设计、标定、分辨率）、材料（辐照/dpa、氚滞留、表征）。
- 准备首次投稿 cover letter、title page、highlights、作者贡献、数据/代码可用性和其他声明。
- 整理推荐审稿人、投稿材料矩阵和提交前完整性检查。
- 对聚变期刊（Nuclear Fusion、PPCF、PoP、FED、PST、NME、FST）按各自格式规范对齐结构与篇幅。
- 对旗舰 `Nature Article` 执行分阶段官网清单：初投稿文件、标题/字数/display 限制、Extended Data、SI、Reporting Summary、伦理和专项材料。

## 典型请求

- “根据这些图和结果写一个聚变论文风格的 abstract。”
- “帮我按装置→诊断→放电选取→分析方法重建实验方法段。”
- “把这些中文放电结果整理成英文 Results 叙事。”
- “根据这篇稿件准备首次投稿 cover letter 和完整 submission package。”

## 你需要提供

- 核心 claim、图表、关键结果、实验事实和目标读者/期刊。
- 目标章节、长度、语言和需要保留的术语（装置参数、shot 号、诊断）。
- 已确认引用、限制条件和不能新增的结论。

## 产出

- 章节大纲、claim-evidence map 或可粘贴正文。
- 对 novelty、significance、证据链和读者路径的修改建议。
- 需要作者确认的事实、引用或图表说明（装置参数、放电窗口、诊断不确定度）。
- 首次投稿材料包、可编辑 LaTeX 模板、缺失信息清单和 `ready / ready_with_author_checks / blocked` 状态。

## 边界

- 不会替作者虚构实验结果、放电参数、统计意义、机制解释或参考文献。
- 如果已有英文草稿只需要句子级润色，优先使用 `fusion-polishing`。
- 如果需要先找文献支撑 claim，优先使用 `fusion-academic-search`。
- 首次投稿材料由本技能处理；返修 cover letter、rebuttal 和逐点回复由 `fusion-response` 处理。

## 相关技能

- `fusion-polishing`：英文润色、翻译和风格收束。
- `fusion-academic-search`：为 claim 匹配并核验支撑文献。
- `fusion-figure`：把图件结论和面板设计对齐到正文叙事。
- `fusion-response`：返修 cover letter、response to reviewers 和返修通信材料。
- `fusion-reviewer`：投稿前模拟审稿。
