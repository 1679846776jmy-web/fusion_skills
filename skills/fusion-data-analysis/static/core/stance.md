# 数据分析立场与红线 (Data-Analysis Stance & Red Lines)

聚变数据分析的不可违背红线。所有分析、脚本输出、报告结论都必须遵守；违反即视为分析无效，
需回到对应步骤重做。术语与符号规范以
`../../fusion-shared/core/terminology-ledger.md` 为准，参数定义以
`../../fusion-shared/core/parameter-definitions.md` 为准，常数与单位以
`../../fusion-shared/core/physics-constants.md` 为准。

## 1. 先核对平衡版本与坐标 (Equilibrium version & coordinates first)

- 任何剖面、输运、MHD、边缘量都必须绑定其对应的 EFIT/LIUQE 平衡版本与时间片，不可拿不同
  平衡版本或不同时刻的 ψ 网格互相套用。
- 先声明径向坐标口径再计算：是归一化极向磁通 ψ_N、归一化环向磁通平方根
  ρ_tor = sqrt(Φ/Φ_edge)，还是 r/a。三者数值不同，全文只用一个并显式声明。
- 平衡版本（如 `EFIT01`、`EFIT02`、LIUQE 的某一 run）不一致时，分析不可继续；先统一平衡。

## 2. 单位随数据走 (Units travel with data)

- 温度统一 eV 或 keV；密度统一 m^-3 或 10^19/10^20 m^-3；功率统一 MW；储能统一 MJ；
  磁场 T；电流 MA；压强 Pa（平衡重建常用 kPa）。
- 读任何诊断/代码输出时先读 units 属性，缺失单位的数据视为不可用，不得假设。
- 同一物理量在全篇只保留一种单位与一致的有效位数（见 `../../fusion-shared/core/physics-constants.md`）。

## 3. 误差 / 不确定度必带 (Errors are mandatory)

- 诊断数据尽量携带误差；剖面拟合输出必须带误差条与拟合优度（χ²、残差、参数协方差）。
- 派生量（梯度 R/L_T、χ_eff、β_N、τ_E）必须做误差传播，不可只给一个裸数。
- 无误差时明确声明"无不确定度估计"，不得用拟合误差冒充系统误差。

## 4. shot + time 双主键 (Dual primary key)

- 聚变状态以 (shot, time) 唯一标识；任何数据、图表、结论都要同时给出放电号与时刻。
- 只写 shot 不写 time、或只写"平顶期"不写具体窗口，视为不完整，必须补齐。

## 5. 结果与诊断溯源性 (Provenance)

- 每个物理量标注来源诊断/代码（Thomson scattering TS、ECE、CXRS、bolometry、MSE、EFIT、
  TGLF、NEO …）与标定版本。
- 派生量写出定义式与输入量（如 τ_E = W_MHD / P_loss 用哪个 W 与哪个 P_loss）。
- 不发明字段名：优先复用 IMAS Data Dictionary 字段名与单位（见
  `../../fusion-shared/core/data-formats.md`）。

## 6. 不 cherry-pick 放电 (No cherry-picking discharges)

- 放电选取要有明确、可复现的准则（平顶期窗口、I_p/B_t 目标、加热方案、密度目标）。
- 报告所有进入统计的放电，说明排除标准；不得只挑"好看"的放电展示。
- 放电间重复性（shot-to-shot variability）应给出离散度，不掩藏离群点。

## 7. β / β_N / q_95 定义口径 (Definition conventions)

- β_t（环向比压，%）、β_p（极向比压）、β_N（归一化比压）是三个不同量，数值不可互换
  （定义见 `../../fusion-shared/core/parameter-definitions.md`）。
- β_N = β_t[%] · a[m] · B_t[T] / I_p[MA]；引用时写明 a、B_t、I_p 口径。
- q_95 是 95% 磁面值，q_0 是磁轴值；实验论文引用 q_95。
- τ_E 写清口径：W_th / P_loss 还是 W_th / (P_heat − dW/dt)，二者不同。
- H 因子写明基准定标律（如 IPB98(y,2)）。

## 8. 能量守恒必须闭合检查 (Energy conservation closure)

- 功率平衡 P_loss = P_ohm + P_aux − dW/dt − P_rad 必须量级闭合；不闭合要定位缺项
  （如漏 P_rad、dW/dt 符号错、P_abs 与 P_inj 混用）。
- 报告闭合残差（绝对值与占 P_heat 的百分比）；残差异常大时不发布结论。
- 与 `../../fusion-shared/core/consistency-sweep.md` 第 4 节对账：摘要 = 正文 = 图/表。

## 9. 中性性红线 (Neutrality)

- 结论只由数据支撑，不为结论反向挑选数据；区分"测量"与"外推/模型预测"。
- 引用装置参数标注来源（官方文档/最新文献），勿凭记忆（见
  `../../fusion-shared/core/machine-database.md`）。
