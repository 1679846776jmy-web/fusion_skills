# 聚变实验方法段模板 (Experimental Method Section Template)

实验论文方法段（Experimental setup / Methods）建议按以下四步展开。数值以 `../../../../fusion-shared/core/machine-database.md` 与 `../../../../fusion-shared/core/parameter-definitions.md` 为核对基准。

## 装置 → 诊断 → 放电选取 → 分析方法

### 1. 装置与位形 (Machine & configuration)

- 装置名与类型（托卡马克/仿星器/球形托卡马克）。
- 机器参数：`R_0`、`a`、`B_t`、`I_p`（给典型值或上限）。
- 位形：`κ`、`δ`、SN/DN、`q_95` 窗口、位形选择的理由。
- 壁条件：第一壁/偏滤器材料、硼化/锂化、脱靶运行与否。

### 2. 诊断 (Diagnostics)

- 每个关键测量量对应的诊断：`T_e`/`n_e`（TS、ECE）、`T_i`/旋转（CXRS）、辐射功率（bolometry）、`q`（MSE/偏振仪）、中子产额（中子诊断）、偏滤器热流（红外/Langmuir 探针）。
- 诊断的空间/时间分辨率与不确定度一句话说明。
- 缩写首次定义（TS、ECE、CXRS、MSE、SNR、LOS）。

### 3. 放电选取 (Shot selection)

- 选取准则：参数窗口（`I_p`、`B_t`、`n_e`、`P_aux`、`q_95`）。
- shot 号列表 + 代表性 shot 表格（shot、时间窗口、主要参数、对应图）。
- 可重复性：现象在多少个放电中复现；排除规则透明。

### 4. 分析方法 (Analysis method)

- 剖面拟合：拟合函数（多项式/tanh/`m`-tanh）、拟合区间、误差估计。
- 平衡重建：EFIT/LIUQE、约束条件（磁探针 + MSE + 偏振仪）、`q_95` 来源。
- 输运/功率平衡：`P_loss = P_ohm + P_aux − dW/dt − P_rad`，`τ_E` 定义口径。
- 归一化量定义：`β_N`、`R/L_T`、`ρ_tor` 的公式与口径。

## 写作要点

- 用过去时描述实验操作与结果；用现在时陈述物理规律。
- 首次出现的每个符号给定义；密度/温度单位全文统一。
- 图注自包含：shot 号、时间窗口、`I_p`、`B_t`、`n_e` 齐备（见 consistency-sweep 的图表对账）。
- 参考 `../paper_type/experimental.md` 的可重复性论述模板结尾收束。
