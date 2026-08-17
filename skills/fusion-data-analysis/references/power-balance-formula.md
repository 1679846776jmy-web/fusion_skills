# 功率平衡公式逐项 (Power Balance Formula)

功率平衡逐项定义、单位与常见陷阱。脚本 `../scripts/power_balance.py` 直接执行闭合检查。符号与
定义以 `../fusion-shared/core/terminology-ledger.md` 与
`../fusion-shared/core/parameter-definitions.md` 为准，单位以
`../fusion-shared/core/physics-constants.md` 为准。

## 1. 公式 (Formula)

能量守恒（整个等离子体控制体）：

```
dW/dt = P_ohm + P_aux − P_rad − P_loss

P_loss = P_ohm + P_aux − dW/dt − P_rad
```

稳态（dW/dt = 0）：P_loss = P_ohm + P_aux − P_rad。

## 2. 逐项定义与单位 (Terms & units)

| 项 | 符号 | 单位 | 来源/说明 |
|----|------|------|-----------|
| 欧姆加热功率 | P_ohm | MW | 感应电流欧姆耗散（电流爬升期显著，平顶期小） |
| 辅助加热功率 | P_aux | MW | NBI + ECRH + ICRH + LHCD 注入功率之和 |
| 辐射功率 | P_rad | MW | bolometry 总辐射 P_rad,tot（含线辐射/轫致辐射/回旋辐射） |
| 储能变化率 | dW/dt | MW | W_MHD 的时间导数（上升期 >0，衰减期 <0） |
| 输运损失功率 | P_loss | MW | 到壁/偏滤器的对流与传导损失（待求量） |
| 储能 | W_MHD | MJ | 动理压强体积分 |

- 单位自洽：W[MJ] / P[MW] = s，故 τ_E = W_MHD / P_loss 直接得秒。

## 3. 约束时间两种口径 (Two τ_E conventions)

- 稳态：τ_E = W_MHD / P_loss（dW/dt ≈ 0）。
- 瞬态：τ_E = W_th / (P_heat − dW/dt)，P_heat = P_ohm + P_aux（
  `../fusion-shared/core/parameter-definitions.md` §3）。
- 二者差 P_rad 项，报告必须写明口径（stance §7）。

## 4. 常见陷阱 (Common pitfalls)

1. **P_abs vs P_inj 混用**：P_aux 写入时声明是注入功率还是吸收功率；NBI 有 shine-through、
   轨道损失，ECRH/ICRH 有耦合效率，吸收功率 < 注入功率。
2. **dW/dt 符号错**：上升期 dW/dt > 0，应从 P_heat 中减去（能量用于增储能）；衰减期 dW/dt < 0，
   储能释放补给损失。
3. **漏 P_rad**：P_rad 含芯部与偏滤器辐射，只算芯部会高估 P_loss。
4. **P_ohm 平顶期忽略**：平顶期感应分量小但可能非零；仅写 P_aux 会低估 P_heat。
5. **单位混用**：温度 eV/keV、储能 MJ、功率 MW 换算（1 keV = 1.602×10^-16 J；MJ/MW = s）。
6. **β/τ_E 口径漂移**：τ_E 用哪个 W、哪个 P_loss 全文一致；β_N 的 a/B_t/I_p 口径一致。
7. **时间窗口错位**：P_aux、P_rad、dW/dt 必须同一时间窗口，不可跨窗口拼接。

## 5. 闭合检查 (Closure check)

- 残差：Res = P_ohm + P_aux − dW/dt − P_rad − P_loss（P_loss 独立估算/测量时）。
- 相对残差：Res / P_heat（P_heat = P_ohm + P_aux），报告百分比。
- 若 P_loss 为待求量（常见），由其余四项直接算出，则无独立残差；此时用 τ_E 与 W_MHD 自洽性、
  以及与 H 因子/IPB98 定标的量级对照做 sanity check。
- 残差异常大时定位缺项（stance §8），不发布结论。

## 6. 示例表格 (Example table)

| 项 | 值 | 单位 |
|----|----|------|
| P_ohm | 0.3 | MW |
| P_NBI + P_ECRH + P_ICRH | 4.0 + 1.0 + 1.5 = 6.5 | MW |
| P_rad | 2.0 | MW |
| dW/dt | +0.5 | MW |
| **P_loss = P_ohm + P_aux − dW/dt − P_rad** | 0.3 + 6.5 − 0.5 − 2.0 = **4.3** | MW |
| W_MHD | 1.2 | MJ |
| **τ_E = W_MHD / P_loss** | 1.2 / 4.3 ≈ **0.28** | s |
