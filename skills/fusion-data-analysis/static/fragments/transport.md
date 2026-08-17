# 输运分析 (Transport Analysis)

覆盖：功率平衡、粒子平衡、有效输运系数 χ_eff / D_eff 推导、TGLF/NEO 对比要点。功率平衡逐项
与陷阱见 `../../references/power-balance-formula.md`，TGLF/NEO 对比见
`../../references/tglf-neo-comparison.md`，脚本 `../../scripts/power_balance.py` 直接算闭合。

## 1. 功率平衡 (Power balance)

能量守恒（控制体为整个等离子体）：

```
dW/dt = P_ohm + P_aux − P_rad − P_loss
P_loss = P_ohm + P_aux − dW/dt − P_rad
```

- P_ohm：欧姆加热；P_aux：辅助加热（NBI + ECRH + ICRH + LHCD 注入功率之和）；P_rad：
  辐射功率（bolometry 总辐射 P_rad,tot）；dW/dt：储能变化率（W_MHD 时间导数，单位 MW）；
  P_loss：输运损失功率（含到偏滤器的对流传导损失）。
- 单位全部 MW；储能 W_MHD 单位 MJ，故 τ_E = W_MHD / P_loss 单位 s（MJ/MW = s）。
- 注意 P_abs（实际吸收）≠ P_inj（注入）：写入 P_aux 时声明是注入还是吸收口径。
- 逐项来源、符号与陷阱见 `references/power-balance-formula.md`；脚本闭合检查见
  `scripts/power_balance.py`。

## 2. 能量约束时间

- 稳态口径（dW/dt ≈ 0）：τ_E = W_MHD / P_loss。
- 瞬态口径：τ_E = W_th / (P_heat − dW/dt)，P_heat = P_ohm + P_aux。二者不同（差 P_rad），
  报告写明口径（`../../fusion-shared/core/parameter-definitions.md` §3）。
- 归一化：H98(y,2) = τ_E / τ_E,IPB98(y,2)，写明基准定标律。

## 3. 粒子平衡 (Particle balance)

- 密度守恒：∂n/∂t + ∇·Γ = S（S 为源，如充气/弹丸/再循环/束注入）。
- 稳态近似下：Γ(ρ) = −D ∇n + V n（扩散 + 对流 pinch），由粒子源积分得到 Γ(ρ)。
- 有效粒子扩散系数 D_eff = −Γ / ∇n（忽略 pinch 或先估 V 后修正）。

## 4. 有效输运系数 χ_eff / D_eff 推导

- 定义（`../../fusion-shared/core/parameter-definitions.md` §3）：
  - 电子热流 q_e = −n_e χ_e ∇T_e → χ_e = −q_e / (n_e ∇T_e)。
  - 离子热流 q_i = −n_i χ_i ∇T_i → χ_i = −q_i / (n_i ∇T_i)。
  - 粒子流 Γ = −D ∇n → D = −Γ / ∇n。
- 流程：由功率平衡把 P_loss 分配到电子/离子通道得到 q_e(ρ)、q_i(ρ)（需平衡假设，如
  e-i 交换功率 P_ei 分配），再用剖面梯度（`profile.md` 的 R/L_T 与 ∇T）除出 χ_e、χ_i。
- 误差：梯度误差（来自剖面拟合）直接进入 χ_eff 误差，必做误差传播；∇T→0 处 χ 发散，
  只报告梯度可信区间内。
- "有效"含义：χ_eff 是总热流对总梯度的比值，含对流/非局域贡献，非纯扩散本征系数。

## 5. TGLF / NEO 对比要点

- NEO（新经典）：回旋/漂移轨道驱动的碰撞输运，给出 χ_i^neo、χ_e^neo、D^neo、粒子 pinch。
- TGLF（回旋朗道流体）：湍流输运，给出 χ_i、χ_e、D、Q/Q_GB（回旋玻姆归一化）。
- 对比判据、输入输出、有效范围见 `references/tglf-neo-comparison.md`；核心结论是
  实验 χ_eff 与 NEO + TGLF 之和（或 TGLF 单独）在同量级内，及剖面刚度/临界梯度行为。

## 6. 输出与 QA

- 报告：功率平衡表（逐项 + P_loss + 闭合残差）、τ_E（口径 + 基准定标律）、χ_e/χ_i/D 剖面
  （± 误差，含平衡假设）、与 NEO/TGLF 对比。
- 能量守恒闭合检查（stance §8）；χ_eff 与 τ_E 自洽（τ_E ≈ W/(∫ 热流 表面积) 量级）。
- 与 `../../fusion-shared/core/consistency-sweep.md` 第 4 节对账。
