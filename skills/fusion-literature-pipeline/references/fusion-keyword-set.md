# 聚变关键词集 (Fusion Keyword Set)

用于 `fusion-literature-pipeline` 的搜索配置（`templates/literature-push-template.md` 的
keywords 字段）。每个子领域给出一组**可直接粘贴到 cron 配置**的规范检索词
（英文索引源用英文，中文源用中文；缩写首现给全称）。

> 完整的分领域→关键词路由表（含组合要点）见
> `../../fusion-academic-search/references/fusion-keyword-routing.md`。本文件是它的
> **管线配置精简版**：术语一致，不重复大表；需要组合检索时回到那份路由表。
> 术语规范写法以 `../../fusion-shared/core/terminology-ledger.md` 为准。

## 子领域 → 关键词集

| 子领域 | 英文关键词集（检索用） | 中文关键词集（中文源/笔记用） |
|--------|------------------------|-------------------------------|
| 托卡马克 | tokamak, H-mode, pedestal, ELM, q_95, β_N, sawtooth, confinement, L-H transition, bootstrap current | 托卡马克、高约束模、台基、边缘局域模、安全因子、归一化比压、锯齿、约束 |
| 仿星器 | stellarator, optimized stellarator, island divertor, neoclassical transport, W7-X, LHD, steady state | 仿星器、优化仿星器、岛偏滤器、新经典输运、稳态 |
| 惯性约束 | inertial confinement fusion, implosion, hot spot, ignition, hohlraum, areal density, Rayleigh-Taylor instability | 惯性约束聚变、内爆、热点、点火、黑腔、面密度、瑞利-泰勒不稳定性 |
| 等离子体材料相互作用 | plasma-facing component, plasma-facing material, tungsten, beryllium, sputtering, erosion, redeposition, retention | 面向等离子体部件、面向等离子体材料、钨、铍、溅射、侵蚀、再沉积、滞留 |
| 加热与电流驱动 | neutral beam injection, ECRH, ECCD, ICRH, LHCD, fast ion, current drive efficiency, bootstrap fraction | 中性束注入、电子回旋加热、电子回旋电流驱动、离子回旋加热、低杂波电流驱动、快离子 |
| MHD 稳定性 | tearing mode, neoclassical tearing mode, resistive wall mode, magnetic island, disruption, runaway electron, ELM control | 撕裂模、新经典撕裂模、电阻壁模、磁岛、破裂、逃逸电子、ELM 控制 |
| 偏滤器物理 | divertor, scrape-off layer, detachment, radiative divertor, impurity seeding, heat flux width, power decay length | 偏滤器、刮削层、脱靶、辐射偏滤器、杂质注入、热通量宽度、功率衰减长度 |
| 诊断开发 | Thomson scattering, electron cyclotron emission, CXRS, motional Stark effect, bolometry, neutron diagnostics, reflectometry, calibration | 汤姆逊散射、电子回旋辐射、电荷交换复合光谱、运动斯塔克效应、测辐射热、中子诊断、反射仪、标定 |
| 聚变材料 | reduced activation ferritic martensitic steel, RAFM, Eurofer, ODS, neutron irradiation, dpa, swelling, helium embrittlement | 低活化铁素体/马氏体钢、Eurofer、氧化物弥散强化钢、中子辐照、每原子位移数、肿胀、氦脆 |
| 氚增殖 | breeding blanket, tritium breeding ratio, tritium retention, tritium permeation, neutron multiplication | 增殖包层、氚增殖比、氚滞留、氚渗透、中子增殖 |

## 排除词 (exclusion terms)

管线配置中建议设置排除词，避免跨领域噪声：

- 通用噪声：review of …, editorial, corrigendum, erratum（除非刻意纳入综述）
- 不相关物理：astrophysics plasma（非聚变）、space plasma、atmospheric plasma、
  low-temperature plasma processing（低温等离子体工艺，与聚变无关）
- 装置缩写误命中时用装置全名+缩写组合消歧（如 NSTX-U vs 其他 NSTX 含义）

## 装置/位形过滤词

把目标装置加入过滤词，显著提升命中精度（装置参数见
`../../fusion-shared/core/machine-database.md`）：

- 托卡马克：EAST, DIII-D, KSTAR, JET, ITER, CFETR, ASDEX Upgrade, TCV, MAST-U, JT-60SA, HL-3
- 仿星器：W7-X, LHD
- 球形托卡马克：NSTX-U, MAST-U, ST40
- 惯性约束：NIF, LMJ

## 使用规则

1. 一个 cron 管线只配 1–2 个子领域，避免关键词堆砌导致召回爆炸。
2. 英文检索用英文列；CNKI/万方等中文源用中文列。
3. 缩写与全称并写（如 `edge localized mode` 与 `ELM`），参数符号与全称并写（如 `q_95` 与 `safety factor`）。
4. 每月复查关键词（研究方向会漂移，见 `SKILL.md` Pitfalls 第 1 条）。
