# `fusion-diagnostics` 技能

[English](README_EN.md)

`fusion-diagnostics` 覆盖 8 种主要聚变等离子体诊断的「标定 → 反演 → 不确定度 → 分析」全链路，只负责"从原始信号到带误差的物理量"这一测量链。平衡/剖面/输运/MHD 交给 `fusion-data-analysis`，装置参数/放电设计交给 `fusion-machine-ops`。

## 适合用它做什么

- 对诊断信号做绝对/相对标定、反演和不确定度传播。
- 从原始信号提取物理量：温度、密度、旋转速度、辐射功率、中子产额、密度剖面等。
- 判定测量条件（如 ECE 光厚/光学薄），扣除被动/主动分量，做空间对齐。

| 诊断 | fragment | 核心分析 |
|------|----------|----------|
| Thomson 散射 (TS) | `static/fragments/thomson-scattering.md` | 波长校准、温度/密度反演、误差传播、空间对齐 |
| ECE 辐射测量 | `static/fragments/ece.md` | 辐射温度校准、光厚/光学薄判定、Te 剖面提取、modes 分析 |
| CXRS | `static/fragments/cxrs.md` | 电荷交换光谱拟合、离子温度/旋转速度/杂质密度、被动分量扣除 |
| Bolometry | `static/fragments/bolometry.md` | 辐射功率反演 (Abel inversion)、辐射剖面重建、Z_eff 估计 |
| 中子诊断 | `static/fragments/neutron.md` | 中子产额校准、DD/DT 中子甄别、快离子损失分析 |
| MSE | `static/fragments/mse.md` | Motional Stark Effect 偏振分析、电场剖面重建、修正项 |
| 反射仪 | `static/fragments/reflectometry.md` | 密度剖面反演、等离子体位置追踪、湍流谱分析 |
| 朗缪尔探针 | `static/fragments/langmuir-probe.md` | I-V 特性拟合、Te/ne 提取、SOL/偏滤器参数 |

## 典型请求

- “对这个 Thomson 散射信号做温度/密度反演，给出误差传播。”
- “从 ECE 信号提取 Te 剖面，判定光厚/光学薄。”
- “对 Bolometry 信号做 Abel 反演，重建辐射剖面并估计 Z_eff。”
- “从朗缪尔探针 I-V 曲线提取 Te/ne 和 SOL 参数。”

## 你需要提供

- 原始信号 + 时间基 + shot/time、诊断几何与视线 (LOS)。
- 标定信息（绝对/相对标定、标定版本）。
- 测量条件（密度范围、磁场、是否有被动/主动分量）。

## 产出

- 带误差的物理量（T_e、n_e、T_i、v_φ、P_rad、Y_n 等）。
- 反演/拟合方法说明、不确定度预算、溯源（shot/time/标定版本）。

## 边界

- 不虚构标定系数、信号或反演结果；误差必报。
- 只做"信号→物理量"，不替代 `fusion-data-analysis` 做下游物理分析。

## 相关技能

- `fusion-data-analysis`：用诊断产出的物理量做平衡/剖面/输运/MHD 分析。
- `fusion-machine-ops`：装置参数与放电设计。
- `fusion-figure`：把诊断剖面画成图。
