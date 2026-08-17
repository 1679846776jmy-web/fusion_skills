# Thomson 散射 (Thomson Scattering, TS)

## 物理原理 (Physical principle)

激光光子被等离子体中的自由电子散射。散射功率正比于电子密度，散射谱的多普勒展宽正比于电子温度：

- 总散射强度：`I_TS ∝ n_e`（绝对强度由 Rayleigh/Raman 标定换算）。
- 谱展宽（热电子 Maxwellian）：散射谱近似 Gaussian，`Δλ ∝ λ_0 √(k_B T_e / m_e c²)`；对给定探测波长 λ，探测强度标度 `∝ n_e / λ²`（吸收 Rayleigh 截面 λ⁻⁴ 与散射截面比的净效果）。
- 结论：**n_e 来自谱积分强度，T_e 来自谱宽**。非热电子（ECRH/LHCD 加热、快电子）时谱形偏离 Gaussian。

## 测量量 (What it measures)

- 电子密度 `n_e`、电子温度 `T_e`（点测量，或沿激光弦的空间多点 1-D 阵列）。
- 电子速度分布（相干/非相干 TS 可判非 Maxwellian）。

## 关键分析步骤 (Key analysis steps)

1. **波长校准**：用光谱灯（Ne/Ar/Hg 等）定标光谱仪像元↔波长关系；确认激光线位置。
2. **通道相对响应**：白光/标准灯 + 已知反射率靶，标定各空间通道间相对灵敏度。
3. **绝对标定**：Rayleigh 散射（充已知压强 N₂/Ar，截面 ∝ 1/λ⁴）或 Raman 散射（N₂ 转动 Raman）给出绝对强度→n_e 的换算因子。
4. **杂散光/背景扣除**：激光波长处的杂散光（镜面/窗反射）与等离子体连续谱本底必须扣除。
5. **谱拟合 → T_e**：对散射谱做 Gaussian（或非 Maxwellian 模型）拟合，谱宽 → T_e。
6. **强度积分 → n_e**：散射谱积分 × 绝对标定因子 → n_e。
7. **空间对齐**：每条光纤/像元映射到散射体积位置，对齐到平衡磁面（ρ 坐标），标定 ΔR。

## 反演/拟合方法 (Inversion / fit method)

- T_e：Gaussian 最小二乘拟合散射谱（热）；非热分布用 Maxwellian+快电子双分量或相干谱拟合。
- n_e：散射谱面积积分（扣除本底）+ Rayleigh/Raman 绝对标定因子。
- 误差：拟合协方差 + 标定因子不确定度传播（见 `references/uncertainty-propagation.md`）。

## 标定方法 (Calibration)

- **绝对**：Rayleigh 散射（N₂/Ar，压强+截面已知）或 Raman 散射（N₂ 转动 Raman，信噪更高）；换算到绝对 n_e。
- **相对**：光谱灯（波长轴）+ 白光/积分球（通道间强度）。
- **波长**：光谱灯线（Ne/Ar/Hg），校验激光线位置。
- 所有标定带版本号；激光能量用能量计同步监测（逐 shot 归一）。

## 不确定度来源 (Uncertainty sources)

- 光子统计（Poisson）噪声 → n_e、T_e 误差。
- 绝对标定因子：充气压强误差、Rayleigh/Raman 截面误差、光路透过率。
- 杂散光扣除残差（尤其低 n_e 时）。
- 谱拟合：非 Maxwellian 假设、本底斜率、T_e–n_e 交叉相关。
- 空间对齐误差：散射体积映射到 ρ 的误差 → 剖面整体平移。

## 常见陷阱 (Common pitfalls)

- 激光波长处杂散光未扣除，低密度下 n_e 虚高。
- 把非热电子分布（ECRH/LHCD/快电子）当作 Maxwellian 拟合，T_e 失真。
- 忘记逐通道相对响应，导致通道间伪梯度。
- Rayleigh 与 Raman 绝对尺度混淆。
- 不同标定版本数据混用、通道死亡未剔除。

## 输出量 (Output quantities)

- `n_e(R)`、`T_e(R)` 剖面（带误差条、ΔR、Δt）。
- 每通道散射体积位置、标定版本、(shot, time)、平衡版本。
