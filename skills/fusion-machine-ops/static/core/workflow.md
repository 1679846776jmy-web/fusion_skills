# 装置运营工作流 (Ops Workflow)

通用 8 步工作流。每步产出物写清；涉及装置参数一律引用
`../../fusion-shared/core/machine-database.md`，涉及定义引用
`../../fusion-shared/core/parameter-definitions.md`，术语规范遵循
`../../fusion-shared/core/terminology-ledger.md`。

## 步骤

1. **确定装置与目标 (identify machine + goal)。**
   明确装置（EAST/DIII-D/NSTX/KSTAR/W7-X/JET/ITER/CFETR…）与研究/运行目标
   （例如：长脉冲 H-mode、高 β_N 先进运行、破裂研究、密度极限标定）。

2. **载入装置参数 (load machine parameters)。**
   从 `machine-database.md` 取 R_0、a、A、κ、δ、B_t、I_p、加热能力、壁材料；
   核对"设计值 vs 当前运行值"与装置版本。

3. **选择放电场景 (choose scenario)。**
   L-mode（低密度/低功率、基准诊断）、H-mode（ELMy、台基 + 高约束）、
   advanced（高 f_BS / 反剪切 / 稳态）、hybrid（q_min~1、长脉冲）。
   依据目标与装置能力选择，见 fragment `discharge-design.md`。

4. **设计放电 (design discharge)。**
   定 I_p、B_t、κ、δ、位形（LSN/USN/DN/limiter）、加热方案（NBI/ECRH/ICRH/LHCD 及功率）、
   密度目标 n_e、q_95 目标。顺序：位形 → 加热预算 → 密度目标。

5. **映射运行空间 (map operating space)。**
   在 β_N vs n/n_GW、q_95 vs I_p、P_aux vs n_e 图上定位目标运行点，
   检查是否落在可运行域并记录裕度，见 fragment `operating-space.md`。

6. **核对限制 (check limits)。**
   Greenwald 密度极限、Troyon β 极限、q_95 下限、Hugill 图、位形控制边界、
   加热/电源能力、偏滤器热负荷，见 fragment `limits.md`。

7. **破裂域判据 (disruption domain)。**
   若目标点接近密度极限、低 q_95、高 β_N 或接近垂直不稳定边界，进入破裂分析并规划缓解
   （fragment `disruption.md` + reference `disruption-mitigation.md`）。

8. **输出报告 (report)。**
   交付放电计划（`../../templates/discharge-plan.md`）或破裂报告（`../../templates/disruption-report.md`），
   含运行点、边界核对、来源（provenance）与未定项。
