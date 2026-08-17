# 放电场景设计 (Discharge Scenario Design)

设计一次放电 = 定位形 + 定加热预算 + 定密度目标 + 选约束模式。所有数值引用
`../../fusion-shared/core/machine-database.md`（装置能力）与
`../../fusion-shared/core/parameter-definitions.md`（定义与公式）。

## 通用设计顺序 (design order)

1. **位形 (configuration)**：I_p、B_t、κ、δ、X-point 位形（LSN/USN/DN/limiter）→ 决定 q_95 与垂直稳定性。
2. **加热预算 (heating budget)**：NBI / ECRH / ICRH / LHCD 功率分配 → 决定可达 β_N 与 L-H 转换。
3. **密度目标 (density target)**：n_e 目标与充气/弹丸注入方案 → 受 Greenwald 极限约束。
4. **时间波形 (waveforms)**：击穿/爬升/平顶/下降各阶段的 I_p、B_t、加热、密度波形。

## 四种场景

### L-mode（低约束模，基准）

- 目标：基准诊断、密度极限/破裂物理、加热吸收研究；无台基。
- 位形：中低 I_p，较高 q_95（≥ 3 更稳），κ/δ 适中。
- 加热：低到中等 P_aux，可纯欧姆加热。
- 密度目标：n_e/n_GW < ~0.5（保守），远离密度极限。
- 约束：τ_E 由 L-mode 定标律估计，H98(y,2) ≈ 1（无台基增强）。

### H-mode（ELMy 高约束模，基线）

- 目标：高约束、高储能，ITER/CFETR 基线；ELM 控制是关键。
- 位形：LSN（常用），κ ~1.7–1.9、δ ~0.3–0.5（取装置能力内中高值），q_95 ~3–5。
- 加热：P_aux > P_LH（L-H 转换功率阈值）以获得并维持 H-mode。
- 密度目标：n_e/n_GW 常取 0.6–0.9（兼顾约束与 ELM/密度极限）。
- 约束：H98(y,2) ~1，台基压强 p_ped 决定储能；注意 ELM 能量损失 ΔW_ELM 与 f_ELM。

### Advanced scenario（先进/稳态运行）

- 目标：高自举电流份额 f_BS、反剪切/弱剪切、稳态或近稳态（f_NI → 1）、内部输运垒 ITB。
- 位形：q_0 > 1（避免锯齿）或反剪切 q_min > 1；q_95 较高（~5–7）。
- 加热：NBI 提供离轴/近轴加热与旋转，LHCD/ECCD 提供电流剖面控制。
- 密度目标：适中，配合 ITB；注意高 β_N 与 RWM 控制。
- 约束：依赖 ITB，τ_E 可显著高于 IPB98(y,2) 预测。

### Hybrid scenario（混合运行）

- 目标：介于 H-mode 与 advanced 之间，q_min ~1、避免强锯齿、长脉冲、中等 f_NI。
- 位形：q_95 ~4.5–5，q_min 略高于 1，I_p 低于同 B_t 基线（如 ITER hybrid 12 MA vs baseline 15 MA）。
- 加热：与 H-mode 类似，ECCD 辅助维持 q 剖面。
- 密度目标：n_e/n_GW ~0.6–0.8。
- 约束：H98(y,2) ~1.2–1.5（经验增强），兼顾稳态与聚变增益。

> 详细 YAML 参数模板见 `../../references/scenario-templates.md`；产出物用
> `../../templates/discharge-plan.md`。
