# 装置限制与安全边界 (Operational Limits & Safety Boundaries)

放电设计与运行必须显式核对以下边界。定义以 `../../fusion-shared/core/parameter-definitions.md`
为准，装置能力以 `../../fusion-shared/core/machine-database.md` 为准。

## 1. Greenwald 密度极限 (density limit)

- n_GW [10^20 m^-3] = I_p[MA] / (π a[m]²)。
- 运行密度 n_e 通常须 < n_GW；接近 n_GW 时进入密度极限破裂风险区。
- 设计目标常取 n_e/n_GW ≤ 0.85–0.9，留裕度。

## 2. Troyon β 极限 (beta limit)

- β_N = β_t[%] · a[m] · B_t[T] / I_p[MA]。
- 理想 MHD：无壁 β_N^no-wall ~2.8，有壁 β_N^with-wall ~3.5–4。
- 超过无壁极限需依赖壁稳定 / 主动反馈（RWM 控制）；设计运行点应低于适用的 β_N 极限并留裕度。

## 3. Hugill 图 (Hugill diagram)

- 以 q_a（或 q_95）为纵轴、1/n̄_e（或 n̄_e）为横轴，用一条经验分界线刻画密度极限。
- 分界线大致对应 n̄_e ∝ B_t/(R q_a)（Murakami/Hugill 标度，经验关系）；
  运行点须位于分界线的可运行侧（低密度侧）。
- 用途：把密度极限与 q_95/I_p 联系起来，可视化"给定电流能容忍多高密度"。

## 4. q_95 下限 (safety factor floor)

- q_95 > 2 是 kink 稳定性的硬边界；多数运行取 q_95 ≥ 3 留裕度。
- I_p 升高、B_t 降低都会降低 q_95；设计时由 I_p/B_t/a/κ/δ 反推并核对。

## 5. 其他运行边界 (other boundaries)

- **位形控制**：κ/δ 受垂直稳定与 PF 线圈能力限制；κ 过高需更强垂直控制。
- **加热/电源能力**：P_aux 受装置加热系统额定功率限制。
- **偏滤器热负荷**：q_peak、λ_q 受靶板材料承受能力限制（MW/m²）。
- **密度–约束权衡**：高密度提升聚变功率但降低 τ_E、逼近 Greenwald；需在 β_N vs n/n_GW 图上权衡。

## 核对清单 (checklist)

- [ ] n_e/n_GW 是否 < 0.9（并留裕度）？
- [ ] β_N 是否低于适用的 Troyon 极限（无壁 2.8 / 有壁 3.5–4）？
- [ ] q_95 是否 > 2（目标 ≥ 3）？
- [ ] 运行点是否落在 Hugill 图可运行侧？
- [ ] κ/δ 是否在装置位形控制能力内？
- [ ] P_aux 是否在加热系统额定范围内？
- [ ] 偏滤器热负荷是否在材料承受范围内？
