# 聚变期刊评分权重 (Fusion Journal Weights)

用于 `fusion-literature-pipeline` 六维评分中的"期刊质量"维度（满分 15 分）。
分级定义（Tier 1/2/3 及完整期刊表）见
`../../fusion-academic-search/references/fusion-journal-tiers.md`；本文件给出**管线评分
可直接套用的权重映射**，两者保持一致。

## 权重映射

| 级别 | 期刊 | 权重系数 | 期刊质量维度分值（满分 15） |
|------|------|:--------:|:---------------------------:|
| Tier 1 | Nuclear Fusion (NF)、Plasma Physics and Controlled Fusion (PPCF)、Physics of Plasmas (PoP) | 1.0 | 12–15 |
| Tier 2 | Fusion Engineering and Design (FED)、Plasma Science and Technology (PST)、Nuclear Materials and Energy (NME)、Fusion Science and Technology (FST) | 0.7 | 8–11 |
| Tier 3 | PRL（通用旗舰，重大结果）、Review of Scientific Instruments、Journal of Nuclear Materials、IEEE Trans. Plasma Science、Contributions to Plasma Physics、Plasma and Fusion Research 等 | 0.5 | 5–8 |
| 会议/机构报告 | IAEA FEC 会议录、ITER/PPPL 技术报告等 | 0（不计） | 0–3 或不计 |

## 计算方式

期刊质量维度原始分 = 论文期刊对应级别的基础档位，再按主题对口度微调：

```
journal_score = tier_base_score × topic_fit_multiplier

tier_base_score: Tier1=14, Tier2=10, Tier3=6.5, PRL(重大结果)=14, 会议/报告=0
topic_fit_multiplier: 高度对口=1.0, 一般对口=0.85, 边缘对口=0.7
```

- 结果四舍五入到整数，并 cap 在 0–15 之间（六维评分"每维封顶"红线）。
- **PRL 例外**：若论文为聚变/等离子体重大结果（如点火、燃烧等离子体、突破性约束结果），
  tier_base_score 直接取 14，不受 Tier 3 基础分限制。
- **会议录/机构报告不计入期刊质量**：只作发现线索，质量维度按 0–3 或直接不计分。

## 与其他维度的关系

- 期刊质量维度与"方法价值/归档价值"独立：一篇 Tier 1 期刊的综述可能方法价值低但归档价值高，不能因期刊高就整体抬分。
- 六维总分仍按 `references/scoring-system.md` 规则重算，不信任子代理算术。

## 使用红线

- 期刊缩写统一（NF、PPCF、PoP、FED、PST、NME、FST），与 `fusion-shared` journal-formats 一致。
- 不把期刊权重当作论文质量的最终判定；高分候选仍需人工精读（`fusion-reader`）。
- 引用期刊名用全称，缩写首现给全称。
