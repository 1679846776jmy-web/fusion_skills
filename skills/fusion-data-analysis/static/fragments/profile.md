# 剖面分析 (Kinetic Profile Analysis)

覆盖：T_e / T_i / n_e / rotation 剖面拟合（多项式 / tanh / mtanh / Gaussian 选择）、梯度标长
R/L_T、R/L_n、剖面对齐与插值、误差传播。术语与符号以
`../../fusion-shared/core/terminology-ledger.md` 为准，定义以
`../../fusion-shared/core/parameter-definitions.md` 为准。脚本
`../../scripts/fit_profile.py` 可直接执行拟合与梯度计算。

## 1. 输入与坐标对齐 (Alignment)

- 数据四要素：machine / shot / time / 诊断（TS 的 T_e、n_e；ECE 的 T_e；CXRS 的 T_i、
  v_φ、杂质密度；反射仪的 n_e）。
- 先映射到通量坐标（`equilibrium.md` 第 3 节）：把 (R) 或 (R,Z) 网格统一到同一 ρ_tor（或
  ψ_N）网格；不同诊断空间分辨率不同，需插值到公共网格。
- 插值：优先样条/线性 + 误差；注明边界处理（外推禁止超出数据范围太远）与映射误差。
- 时间对齐到同一平衡时间片；记录每个点的误差（σ_y）。

## 2. 拟合模型选择 (Model choice)

| 模型 | 形式 | 适用 |
|------|------|------|
| 多项式 | y(ρ) = Σ_k c_k ρ^k | 平滑剖面、无台基的 L-mode 或芯部剖面 |
| tanh / mtanh | y = C + (H/2)(1 − tanh((ρ−ρ_ped)/Δ)) | 有台基（pedestal）的 H-mode 边缘剖面 |
| Gaussian | y = C + A exp(−(ρ−ρ0)²/(2σ²)) | 局部峰（杂质积累、ITB 内峰） |

- 选择原则：先看物理结构再选函数；台基型用 tanh/mtanh（参数 ρ_ped、Δ 即台基位置与宽度，
  与 `edge-plasma.md` 联动）；平滑芯部用低阶多项式（阶数勿过高，避免过拟合，用 χ²/残差和
  参数误差判据）。
- 权重：按 1/σ_y² 做加权最小二乘；无误差则等权并声明。
- 输出：拟合参数 + 协方差矩阵 + χ²/ν + 残差分布。

## 3. 梯度标长 R/L_T 与 R/L_n

- 归一化温度梯度：R/L_T = −R ∇T/T = −R (dT/dρ)(dρ/dr)/T；中平面近似 dρ/dr ≈ 1/a，
  严格用磁面几何 R(ρ)（`equilibrium.md`）。
- 同样定义 R/L_n = −R ∇n/n。R 取磁面大半径 R(ρ)。
- 由拟合函数解析求导 dT/dρ（`fit_profile.py` 对多项式/tanh/Gaussian 给出解析导数），
  再由误差传播算 σ(R/L_T)。
- 报告 R/L_T 剖面并标注临界梯度 (R/L_T)_crit（若引用）与剖面刚度判断。

## 4. 误差与不确定度

- 诊断误差：区分统计误差（σ_y）与系统误差（标定、映射、谱拟合系统差），后者单独列出。
- 拟合误差：由协方差矩阵 Cov = (Jᵀ W J)⁻¹ 传播到参数与梯度；`fit_profile.py` 输出
  σ(R/L_T)。
- 过度拟合检查：交叉验证或比较不同阶数/模型；高次多项式在边缘外推处梯度误差急剧放大，标注。

## 5. 输出与 QA

- 报告：每个剖面 = 拟合模型 + 参数（± 误差）+ 残差 + χ²；梯度剖面 R/L_T、R/L_n（± 误差）；
  坐标口径与插值方法；误差来源清单。
- 与 `../../fusion-shared/core/consistency-sweep.md` 对账：T_e/T_i/n_e 符号下标规范、
  单位一致（eV/keV、m^-3/10^19 m^-3）、有效位数一致。
- 剖面若用于输运（χ_eff 推导），把梯度误差一并传入（`transport.md`）。
