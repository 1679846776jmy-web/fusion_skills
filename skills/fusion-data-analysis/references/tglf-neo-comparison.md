# TGLF / NEO 对比 (TGLF / NEO Comparison)

TGLF（TGLF 回旋朗道流体，湍流输运）与 NEO（新经典输运）的输入输出、对比判据与使用注意。符号
以 `../fusion-shared/core/terminology-ledger.md` 为准，定义以
`../fusion-shared/core/parameter-definitions.md` 为准。二者都依赖平衡与剖面输入（
`static/fragments/equilibrium.md`、`static/fragments/profile.md`）。

## 1. 角色分工 (Roles)

- **NEO**：回旋/漂移轨道 + 库仑碰撞驱动的新经典输运，给出 χ_i^neo、χ_e^neo、D^neo 与粒子
  pinch（Ware pinch）。是输运的"底"，不可忽略，尤其离子通道。
- **TGLF**：回旋动理线性化 + 饱和规则的湍流输运模型，给出 χ_i、χ_e、D、粒子流、动量流，常以
  回旋玻姆单位归一化输出。
- 对比目标：实验有效输运系数 χ_eff（由 `transport.md` §4 推导）能否被 NEO + TGLF（湍流）之和
  解释；两者量级、剖面形状、临界梯度行为是否一致。

## 2. 输入 (Inputs)

两者共享同一平衡 + 剖面，保证输入一致是对比前提：

- 平衡：q(ρ)、磁剪切 s、κ、δ、R/a、几何（磁面度规）、B_t、I_p（来自 G-EQDSK/EFIT）。
- 剖面：T_e(ρ)、T_i(ρ)、n_e(ρ)、n_i/杂质、rotation（可选）、Z_eff。
- TGLF 另需：离子种类与质量、杂质、碰撞率、e-i 交换、回旋玻姆归一化参考。
- NEO 另需：杂质种类与电荷态（多离子）、碰撞率。

输入不一致（不同平衡版本、不同剖面拟合、不同 Z_eff）时对比无效——先统一输入（stance §1）。

## 3. 输出 (Outputs)

| 量 | NEO | TGLF |
|----|-----|------|
| 离子热输运 | χ_i^neo | χ_i (turbulent) |
| 电子热输运 | χ_e^neo | χ_e (turbulent) |
| 粒子输运 | D^neo, pinch | D, 粒子流 |
| 归一化 | 物理单位 m²/s | 常给 Q/Q_GB 或 χ_GB 归一化 |

- 回旋玻姆单位换算：χ_GB = ρ_s² c_s / a（ρ_s 离子声回旋半径、c_s 声速），换算回 m²/s 用装置
  参数（`../fusion-shared/core/physics-constants.md`）。

## 4. 对比判据 (Comparison criteria)

1. **同量级**：χ_eff 与 χ_neo + χ_turb（或 TGLF χ 单独）在同一量级；数量级差 > 一个量级需
   说明（缺失物理、输入误差、测量系统差）。
2. **剖面形状**：输运峰/台基位置、梯度驱动区是否一致；TGLF 的临界梯度 (R/L_T)_crit 与
   profile 刚度行为（`static/fragments/profile.md` §3）。
3. **通道分解**：电子 vs 离子通道分别对比，勿只看总量（e-i 交换分配影响 χ_e/χ_i）。
4. **归一化自洽**：TGLF 输出换算回 m²/s 后与 χ_eff、χ_neo 同单位再比。
5. **误差带**：χ_eff 的梯度误差（剖面拟合传播）与 TGLF 输入敏感性都要带，重叠才算一致。

## 5. 常见陷阱

- 输入平衡/剖面不同步 → 对比无意义。
- 忽略 NEO 底、只比 TGLF 湍流 → 高估湍流占比。
- 单位/归一化混用（χ_GB 与 m²/s 直接比数值）。
- Z_eff、杂质种类不一致 → 碰撞率与 e-i 交换不同。
- 临界梯度与刚度的定性结论过强（数据只覆盖有限梯度范围时不下定论）。

## 6. 输出与 QA

- 报告：输入版本（平衡/剖面/Z_eff）、χ_i/χ_e/D 的 χ_eff vs NEO vs TGLF 对比图（同单位）、
  通道分解、临界梯度/刚度判断、误差带。
- 与 `../fusion-shared/core/consistency-sweep.md` 对账；术语 χ_i/χ_e/D 下标规范。
