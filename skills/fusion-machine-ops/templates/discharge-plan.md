---
machine: {MACHINE}
shot: {SHOT_NUMBER}
scenario: {L-mode|H-mode|advanced|hybrid}
Ip: {MA}
Bt: {T}
kappa: {κ}
delta: {δ}
heating:
  NBI: {MW}
  ECRH: {MW}
  ICRH: {MW}
  LHCD: {MW}
density_target:
  n_e: {10^19 m^-3}
  n_over_n_GW: {—}
configuration: {LSN|USN|DN|limiter}
---

# 放电计划单 — {MACHINE} #{SHOT_NUMBER}

## 1. 目标 (goal)

{一句话目标：研究目的 / 运行目标}

## 2. 装置参数 (machine parameters)

从 `../fusion-shared/core/machine-database.md` 引用并标注来源：

- R_0 = {m}，a = {m}，A = {—}
- B_t = {T}（上限 {…}），I_p = {MA}（上限 {…}）
- 壁材料：{…}；加热系统：{…}

## 3. 位形 (configuration)

- κ = {…}，δ = {…}，X-point 位形 = {…}
- q_95 = {…}（由 I_p/B_t/a/κ/δ 反推，≥ 2，目标 ≥ 3）

## 4. 加热方案 (heating plan)

- 加热源与功率分配、注入时刻/波形。
- L-H 转换（H-mode 时）：P_aux 与 P_LH 的比较。

## 5. 密度目标 (density target)

- n_e 目标、n_GW = I_p/πa²、n_e/n_GW 份额。
- 充气 / 弹丸注入方案。

## 6. 运行空间核对 (operating-space check)

- β_N（目标 vs Troyon 极限：无壁 2.8 / 有壁 3.5–4）。
- 运行点在 β_N vs n/n_GW、q_95 vs I_p、P_aux vs n_e 图中的位置与裕度。

## 7. 限制与安全边界 (limits)

- Greenwald / Troyon / Hugill / q_95 / 位形控制 / 偏滤器热负荷逐项核对结果。

## 8. 破裂风险 (disruption risk)

- 是否接近破裂域；若接近，列出缓解措施（见 `../references/disruption-mitigation.md`）。

## 9. 来源与未定项 (provenance & open items)

- 参数来源、待核项、占位符清理确认。
