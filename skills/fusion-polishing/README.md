# `fusion-polishing` 技能

[English](README_EN.md)

`fusion-polishing` 用于把聚变领域学术手稿文本润色、重构或翻译成投稿级简洁英文，同时保持作者原意、证据边界和引用意图。额外覆盖聚变术语风格、物理符号规范和聚变期刊语言风格差异。

## 适合用它做什么

- 将中文学术段落（含放电日志、实验记录）翻译为投稿可用英文。
- 精简冗长句子，增强论证顺序和段落推进。
- 按目标期刊范式调整摘要、引言、结果、讨论或标题。
- 统一聚变术语拼写：`H-mode` vs `H mode`、`ELM` vs `ELMs`、`q-profile` vs `q profile`、`β_N` 写法、`T_e` vs `Te`、`SOL` 大写。
- 规范物理符号：矢量/张量、上下标、希腊字母、导数/梯度/平均值。
- 按聚变期刊（NF、PPCF、PoP、FED、PST、NME、FST）调整拼写与语域。
- 区分 research paper 与 methods paper 的写作重点。
- 检查 AI 味、夸张声称、过度因果表达和不自然搭配。
- 对全文或多轮修改稿执行一致性扫描，定位术语、单位、数值精度和内部声称漂移。

## 方法来源

- 写作策略：学术写作课程笔记中的沙漏结构、读者工作流和章节职责。
- 发表论文模式：精选文章 section moves。
- 短语支持：Academic Phrasebank 中适合学术论文的表达族。
- 聚变专用：`references/fusion-terminology-style.md`、`references/physics-notation.md`、`references/fusion-journal-style.md`。

## 典型请求

- “把这段中文放电结果翻译成英文，保持克制，术语用 H-mode 而不是 H mode。”
- “润色 abstract，不要改变事实和引用意图，`T_e` 下标统一。”
- “这段 introduction 太像 AI 写的，帮我重构逻辑和语言。”
- “投 Nuclear Fusion，帮我按 NF 的语言风格和拼写惯例收敛全文。”

## 你需要提供

- 原文、目标章节、论文类型、目标期刊和希望保留的术语。
- 不能改变的事实、数据、引用和专有表达（装置参数、shot 号、诊断）。
- 期望输出：只给改写版，还是给修改说明和风险标记。

## 产出

- 可粘贴的英文改写或中英对照版本。
- 关键修改说明：逻辑重排、语气收敛、术语统一和声称边界。
- 术语/符号规范替换清单（如 `Te→T_e`、`H mode→H-mode`）。
- 全文一致性风险清单；机械扫描结果逐条回到上下文确认后再修改。
- 需要作者确认的事实或引用意图。

## 边界

- 不会替作者新增结果、机制、统计意义或未给出的引用。
- 不会为了更像某期刊而夸大 novelty、causality 或 generality。
- 如果需要从零搭建论文章节，优先使用 `fusion-writing`。

## 相关技能

- `fusion-writing`：章节级起草和论证重建。
- `fusion-response`：返修回复信和 cover letter 语言。
- `fusion-statistics`：统计文本、图注和审稿统计回复。
