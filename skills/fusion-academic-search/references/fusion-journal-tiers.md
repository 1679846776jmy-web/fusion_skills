# 聚变期刊分级与加权 (Fusion Journal Tiers & Weighting)

用于检索结果排序、文献管线评分（联动 `fusion-literature-pipeline/references/fusion-journal-weights.md`）
和综述选题判断。分级以聚变/等离子体领域公认旗舰刊为 Tier 1，工程与材料类为 Tier 2。

## 1. 分级

### Tier 1 — 聚变/等离子体旗舰期刊（权重最高）

| 期刊 | 缩写 | 出版方 | 定位 |
|------|------|--------|------|
| Nuclear Fusion | NF | IAEA | 聚变领域旗舰，实验+理论+综述，装置结果首选 |
| Plasma Physics and Controlled Fusion | PPCF | IOP | 聚变与受控聚变物理，与 NF 并列核心 |
| Physics of Plasmas | PoP | AIP | 等离子体物理基础，理论/模拟/基础实验 |

### Tier 2 — 聚变工程/材料/区域期刊（次高）

| 期刊 | 缩写 | 出版方 | 定位 |
|------|------|--------|------|
| Fusion Engineering and Design | FED | Elsevier | 聚变工程与设计、装置技术、部件 |
| Plasma Science and Technology | PST | IOP (中科院等离子体所) | 聚变与等离子体科学与技术，含装置成果 |
| Nuclear Materials and Energy | NME | Elsevier | 聚变材料与等离子体-壁相互作用 |
| Fusion Science and Technology | FST | ANS/Taylor & Francis | 聚变科学与技术，含氚增殖、包层、工程 |

### Tier 3 — 其他相关期刊（基础权重，按主题加分）

| 类别 | 期刊示例 | 何时计入 |
|------|----------|----------|
| 通用物理旗舰 | Physical Review Letters (PRL)、Physical Review E | 重大聚变/等离子体结果，信号极强，单独高权重处理 |
| 诊断/仪器 | Review of Scientific Instruments (RSI) | 诊断开发类论文 |
| 材料 | Journal of Nuclear Materials (JNM) | 辐照损伤、PFM 材料 |
| 通用等离子体 | IEEE Transactions on Plasma Science、Contributions to Plasma Physics、Plasma and Fusion Research | 领域外延或技术类 |
| 会议/技术报告 | IAEA FEC 会议录、机构报告 | 作为补充线索，不作质量主判据 |

## 2. 加权与评分指导

在"期刊质量"维度（占文献管线六维评分 15 分，见 `fusion-literature-pipeline`）上按下表加权：

| 级别 | 权重系数 | 期刊质量维度分值 (满分 15) | 说明 |
|------|:--------:|:---------------------------:|------|
| Tier 1 | 1.0 | 12–15 | 旗舰刊，直接按影响力与匹配度给高分 |
| Tier 2 | 0.7 | 8–11 | 工程/材料/区域刊，主题对口时给中高分 |
| Tier 3（含 PRL） | 0.5 | 5–8 | 基础分；PRL 等通用旗舰按"重大结果"单独上调至 12–15 |

- **PRL 特殊处理**：PRL 属通用物理旗舰，若论文是聚变/等离子体重大结果，期刊质量维度可给满档（12–15），不受 Tier 3 基础分限制。
- **不看分区论英雄**：Tier 2 工程刊（如 FED/NME）在装置工程、材料辐照、氚增殖主题上可能比 Tier 1 更对口；分级是"领域相关性"而非绝对优劣。
- **会议录/机构报告不计入期刊质量**：只作发现线索与补充证据，质量维度按 0–3 分或不计。

## 3. 与源分级的区别

- 本文件的 Tier 是**期刊/出版物质量分级**，用于结果排序与评分。
- `references/source-tiers.md` 的 T1/T2/T3 是**数据源的可靠性分级**（API 质量与回退策略）。
- 二者正交：一篇 NF 论文（期刊 Tier 1）既可能来自 CrossRef（源 T1），也可能来自 INIS（人工源）。

## 4. 使用红线

- 期刊缩写统一：NF、PPCF、PoP、FED、PST、NME、FST（与 `fusion-shared` journal-formats 一致）。
- 不把 Tier 当作论文质量的最终判定；高分候选仍需人工精读（见 `fusion-reader`）。
- 引用期刊名时用全称，缩写首现给全称。
