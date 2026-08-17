# `fusion-machine-ops` 技能

[English](README_EN.md)

`fusion-machine-ops` 负责装置运营与放电设计：装置参数、放电场景设计、运行空间映射、破裂分析与缓解、装置限制与安全边界。装置参数只引用共享 `fusion-shared/core/machine-database.md`，本技能从不复制其数值。

## 适合用它做什么

- 设计放电场景（L-mode / H-mode / advanced scenario / hybrid scenario），给出 Ip/Bt/κ/δ、加热功率、密度目标、位形。
- 做运行空间映射：β_N vs n/n_GW、q_95 vs I_p、P_aux vs n_e。
- 分析破裂：破裂分类、前兆（locked mode、VDE、杂质辐射崩塌、逃逸电子）、缓解策略（MGI/SPI）。
- 核对装置限制与安全边界：Greenwald 密度极限、Troyon β 极限、Hugill 图、q_95 运行边界。

## 典型请求

- “设计一个 EAST H-mode 放电场景，给出 Ip/Bt/κ/δ、加热功率和密度目标。”
- “标出这个放电在 β_N vs n/n_GW 运行空间中的位置。”
- “分析这次破裂的前兆，并给出 MGI/SPI 缓解建议。”
- “核对这个运行点是否超出 Greenwald/Troyon 极限。”

## 你需要提供

- 装置与放电目标（场景类型、约束模式、脉冲长度）。
- 期望的运行参数（Ip、Bt、n_e 目标、加热预算、位形）。
- 破裂事件（如有）的 shot/time 和诊断证据。

## 产出

- 放电计划单（YAML frontmatter + 正文），含运行点与限制核对。
- 运行空间图说明、β_N / n_GW / q_95 数值。
- 破裂报告与缓解建议。

## 边界

- 不虚构装置参数或运行点；装置参数以 `machine-database.md` / 官方文档为准。
- 不替代 `fusion-data-analysis` 做平衡/输运分析，也不替代 `fusion-experiment-log` 做日志记录。

## 相关技能

- `fusion-data-analysis`：平衡/剖面/输运分析。
- `fusion-experiment-log`：放电日志记录。
- `fusion-diagnostics`：破裂前兆诊断信号分析。
- `fusion-proposal`：把运行设计写进基金申报书。
