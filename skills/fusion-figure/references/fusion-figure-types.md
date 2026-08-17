# 聚变图表类型指南 (Fusion Figure Types Guide)

聚变论文常见图型的设计规范。符号与参数定义见 `../../fusion-shared/core/parameter-definitions.md`、`../../fusion-shared/core/terminology-ledger.md`；通用配色/排版见本 skill 的 `design-theory.md` 与 `chart-types.md`。

## 1. 磁面图 / 平衡图 (Flux-surface / equilibrium plots)

- 画 Grad-Shafranov 平衡的磁面（ψ 等高线）叠加等离子体边界（separatrix/LCFS）、第一壁/限制器轮廓、X 点、磁轴。
- 标注 `R`（水平）与 `Z`（垂直）坐标，单位 m；给出 `q_95`、`κ`、`δ`、`l_i`、`β_N`。
- **Do**：用不同线型区分 LCFS（实线）、壁（虚线）、诊断视线（LOS，点线）。
- **Don't**：磁面密到糊成一团；宜对数/等间距稀疏取 ψ 值（如 0.1、0.2、…、0.9）。
- 平衡来源写清（EFIT/LIUQE + 约束条件），如 `EFIT + MSE + polarimetry`。

## 2. 径向剖面图 (Radial profile plots)

- x 轴归一化半径 `ρ_tor` 或 `r/a`（0→1，全文一种口径）；y 轴 `T_e`、`T_i`、`n_e`、`q`、`v_φ`、`χ_e` 等。
- 多剖面叠加时用统一色系，突出 H-mode 台基（pedestal）结构；可叠加误差棒/置信带。
- **Do**：标注归一化梯度区（`R/L_T` 峰值位置）、台基宽度 `Δ_ped`、台基顶 `T_ped`。
- **Don't**：不同物理量共用一条 y 轴（量纲不同）；除非双轴并显式标注。
- 给剖面拟合线 + 数据点（区分实测与拟合）。

## 3. 时间演化图 (Time-trace / time-evolution plots)

- x 轴时间（s）；多面板堆叠展示 `I_p`、`B_t`、`n_e`、`T_e`、`P_aux`（NBI/ECRH/LHCD 功率）、`P_rad`、`W_MHD`、`q_95`、ELM 尖峰。
- 关键事件用竖线标注：L-H 转换、ELM、破裂（disruption）、充气（gas puff）、弹丸注入（PI）。
- **Do**：堆叠子图共享 x 轴，只画一次时间刻度；标注 shot 号与时间窗口。
- **Don't**：把无关通道塞满同一面板；ELM 高频尖峰应单独放大窗口（inset）。

## 4. 稳定性图 (Stability diagrams)

- `β_N` vs `l_i` 或 `β_N` vs `q_95`、`n_e` vs `T_e` 运行空间图；叠加 Troyon 极限 `β_N,max`、Greenwald 密度极限 `n_GW`、no-wall/with-wall 极限。
- 标出稳定区/不稳定区（理想 MHD / RWM / NTM 边界）；用不同标记区分放电类型（稳定 vs 破裂）。
- **Do**：给出极限线来源（代码 + 版本，如 MARS-F）；用箭头示意运行轨迹。
- **Don't**：把不同装置/不同定义的数据混在一张图（β_N 的 a/B_t/I_p 口径须一致）。

## 5. H-mode 转换图 (L-H transition plots)

- 展示 `P_LH`（功率阈值）附近转换：`P_aux` 或 `P_sep` vs `n_e`、`B_t`；或 `W_MHD`/`T_ped` 在转换前后的台阶。
- 叠加功率阈值定标（如 ITPA 定标），标出转换时刻。
- **Do**：同时画转换前后两个约束态（L-mode/H-mode）的剖面或储能对比。
- **Don't**：只画一条时间迹线不标转换判据（用 `dW/dt` 或 Dα 信号判定）。

## 6. 偏滤器排热图 (Divertor heat-flux plots)

- 靶板热流 `q_∥`/`q_peak` vs 靶板坐标（或 `R`）；叠加红外相机二维热流云图。
- 标出打击点（strike point）、`λ_q`（功率衰减长度）、脱靶（detachment）前后对比。
- 单位 `MW/m²`；`λ_q` 用 `mm`。
- **Do**：附着态/脱靶态对比，标注 `T_e`、`n_e` 靶板值；给 e 折长度拟合线。
- **Don't**：忽略 strike point 移动；热流峰位置随位形漂移，需对齐打击点再叠加。

## 7. 中子产额图 (Neutron yield plots)

- `Y_n`（或 `S_n`）时间演化，叠加 `P_NBI`、`T_i`；标注 D-D（2.45 MeV）与 D-T（14 MeV）中子区分（按脉冲高度/飞行时间甄别）。
- 标定中子产额（`neutrons/s`），给标定不确定度。
- **Do**：D-D/D-T 用不同颜色/标记；给出快离子损失对产额影响的讨论指向。
- **Don't**：把未标定的原始计数当绝对产额画；区分"计数率"与"标定产额"。

## 通用红线 (Cross-cutting)

- 每个面板给面板标签（a/b/c…）与图注；图注自包含（装置、shot、`I_p`、`B_t`、`n_e`、时间/空间窗口）。
- 单位统一（SI；温度 eV/keV；密度 m^-3；热流 MW/m²；`λ_q` mm）。
- 符号下标规范（`T_e`、`q_95`、`β_N`、`λ_q`），见 physics-notation。
- 交付前跑 `scripts/validate_figure.py` + `scripts/audit_pdf_text.py`，逐面板目检。
