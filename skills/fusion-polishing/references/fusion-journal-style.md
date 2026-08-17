# 各聚变期刊语言风格差异 (Fusion Journal Language-Style Differences)

润色时按目标期刊调整语言/排版倾向。完整格式要求见 `../../fusion-shared/journal-formats/<name>.md`；本文件聚焦**语言风格与措辞倾向**差异。

## 1. 拼写惯例 (Spelling conventions)

| 期刊 | 出版方 | 拼写倾向 |
|---|---|---|
| Nuclear Fusion (NF) | IAEA | 英美拼写均可，**全文一致**；术语拼写遵守本 skill 库 terminology-ledger |
| Plasma Phys. Control. Fusion (PPCF) | IOP | 传统偏**英国英语**（-ise、colour、centre），以投稿说明为准 |
| Physics of Plasmas (PoP) | AIP | **美式英语**（-ize、color、center） |
| Fusion Eng. Design (FED) | Elsevier | 英美均可，全文一致；工程术语按领域惯例 |
| Plasma Sci. Technol. (PST) | IOP | 偏英国英语；国内作者需中译英，术语对齐双语对照表 |
| Nucl. Mater. Energy (NME) | Elsevier | 英美均可；材料/PSI 术语（dpa、appm、sputtering）规范 |
| Fusion Sci. Technol. (FST) | ANS/T&F | 英美均可；技术/工程语域 |

## 2. 语域与措辞倾向 (Register & diction)

- **NF / PPCF / PoP（物理导向）**：物理严谨性优先，允许密集符号与公式；用词精确、克制，避免 marketing 语气；`H98(y,2)`、`β_N`、`q_95` 等必须给定义或引用标准定义。
- **PST**：物理严谨但可读性略放宽；中文作者常见"中式英语"结构，需按英文论文沙漏结构重排；首次定义给出英文全称。
- **FED（工程导向）**：工程语域，强调 requirement / design margin / manufacturability；多用 "is designed to", "meets the requirement", "design margin of"；少用物理前沿措辞。
- **NME（材料/PSI）**：材料科学语域，强调条件可复现（irradiation dose in dpa、temperature、fluence）；"as-received / annealed / irradiated" 等状态词精确。
- **FST（技术）**：技术报告语域，中性客观；系统/子系统的功能描述与性能指标并重。

## 3. 时态与语态 (Tense & voice)

- 实验/模拟方法与结果：过去时（"The discharge was run at …"）。
- 物理规律、通用结论：现在时（"ELMs degrade pedestal confinement"）。
- 工程论文倾向被动语态描述设计（"The divertor was designed to withstand …"）；物理论文可适度用 we/主动态。
- 避免用散文复述图表数字（见 consistency-sweep 第 6 节）。

## 4. 摘要与标题倾向 (Abstract & title)

- NF/PPCF：摘要 < 300 词，可结构化；标题信息密度高（装置 + 现象 + 关键量）。
- PoP：摘要 < 250 词；标题偏理论（方程/机制/定标律）。
- FED/NME/FST：摘要 < 250 词（Elsevier/ANS 惯例）；标题突出工程/材料对象与性能指标。
- 聚变论文标题常见模式：`[现象/机制] in [装置]`、`[诊断/方法] for [量] measurement on [装置]`、`[参数] scaling of [现象]`。

## 5. 图注语言 (Figure captions)

- 图注自包含：shot 号、装置、`I_p`、`B_t`、`n_e`、时间窗口齐备（NF/PPCF/PoP 尤其强调）。
- 材料图注标注辐照条件与标尺：`dpa`、温度、scale bar（NME/FST）。
- 工程图注标注工况/尺寸/材料牌号（FED）。
- 图注勿复述正文，一句话点明面板结论。

## 6. 润色执行清单

1. 确定目标期刊 → 查 `../../fusion-shared/journal-formats/<name>.md` 与本文第 1 节拼写倾向。
2. 对齐术语拼写（terminology-ledger）与下标（physics-notation）。
3. 调整语域：物理/工程/材料三档措辞。
4. 检查摘要词数、标题信息密度、图注自包含性。
5. 全文一致性扫描（consistency-sweep），报告术语/单位/数值变体。
