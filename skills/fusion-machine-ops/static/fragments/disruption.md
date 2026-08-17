# 破裂分析 (Disruption Analysis)

破裂是等离子体约束的灾难性丧失，依次经历前兆、热猝灭(TQ)、电流猝灭(CQ)，并可能伴随
垂直位移事件(VDE)与逃逸电子(RE)。分析必须以诊断证据为准。术语规范见
`../../fusion-shared/core/terminology-ledger.md`。

## 破裂分类 (classification)

| 类型 | 触发 | 特征前兆 |
|------|------|----------|
| 密度极限破裂 | n_e 逼近 n_GW，辐射增强 | 边缘冷却、杂质辐射崩塌、locked mode |
| 低 q / 电流破裂 | 高 I_p、低 q_95 | 大模 MHD、NTM 增长、locked mode |
| 垂直不稳定 | κ 过高 / 位形失控 | 垂直位移 VDE、增长率 γ 上升 |
| 杂质注入 | 杂质大量进入 | 辐射功率 P_rad 陡增、温度崩塌 |
| 逃逸电子破裂 | CQ 期间 RE 束形成 | HXR 信号、RE 电流 |

## 前兆 (precursors)

- **locked mode（锁模）**：m/n 撕裂模旋转停止并锁定，常是破裂的直接前兆；由 Mirnov 线圈探测。
- **VDE（垂直位移事件）**：等离子体垂直位置失稳，位移随时间增长；由磁诊断 + 位形控制信号判定。
- **杂质辐射崩塌 (radiative collapse)**：P_rad 上升、T_e 崩塌、n_e 边缘冷却；bolometry + SXR/ECE。
- **逃逸电子 (runaway electrons)**：CQ 中电场加速电子成相对论 RE 束；HXR 诊断。
- **大模 MHD 活动**：锯齿崩塌、NTM、locked mode 增长。

## VDE（垂直位移事件）

- 拉长位形（κ 大）需主动垂直控制；控制失效时等离子体垂直漂移 → 接触壁 → CQ 加速。
- 后果：高局部热负荷、晕电流 (halo current)、结构受力。
- 缓解：垂直位置控制线圈、位形降 κ、及时触发缓解注入。

## 逃逸电子 (runaway electrons)

- CQ 期间环向电场 E ∝ dI_p/dt；当 E 超过临界场 E_c 时电子被加速为 RE。
- RE 束携带大量电流与能量，脱靶后对第一壁造成集中损伤。
- 缓解：MGI/SPI 提高密度增加碰撞阻尼、位形控制避免 RE 束聚焦。

## 缓解 (mitigation)

- **MGI（大量气体注入）**：快速注入大量惰性气体（Ar/Ne/He），在 TQ/CQ 前辐射耗散能量。
- **SPI（破碎弹丸注入）**：将大弹丸破碎成碎片注入，穿透更深、混合更均匀，是 ITER 首选。
- 详细策略见 `../../references/disruption-mitigation.md`。

## 分析步骤

1. 用时间轴证据定位前兆出现时刻（locked mode onset、VDE onset、P_rad 上升、HXR 信号）。
2. 判定破裂类型与阶段（TQ / CQ 时刻）。
3. 评估后果（热负荷、halo current、RE 能量/电流）。
4. 提出缓解方案与后续放电调整。
5. 用 `../../templates/disruption-report.md` 输出报告。
