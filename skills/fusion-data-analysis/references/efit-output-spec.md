# EFIT 输出量清单 (EFIT Output Specification)

EFIT/LIUQE 平衡重建代码的输出量清单：名称、符号、单位、来源与使用注意。字段名以各装置实际
输出为准（不同装置/版本的字段名略有差异），符号与定义以
`../fusion-shared/core/terminology-ledger.md` 和 `../fusion-shared/core/parameter-definitions.md`
为准。本清单供解析与解释，不发明字段名；优先复用 IMAS Data Dictionary 名称（
`../fusion-shared/core/data-formats.md` §3）。

## 1. 全局量 (Global / scalar quantities)

| 量 | 符号 | 单位 | 说明 |
|----|------|------|------|
| 等离子体电流 | I_p | MA | 平衡约束输入 |
| 真空环向场 | B_0 | T | 参考半径 R_centr 处真空场（G-file 的 bcentr） |
| 磁轴位置 | R_axis, Z_axis | m | 磁轴 R/Z |
| 轴上极向磁通 | ψ_axis (psimag) | Wb/rad | |
| 边界极向磁通 | ψ_bry (psibry) | Wb/rad | LCFS 处 |
| 极向比压 | β_p | — | pres 积分派生 |
| 环向比压 | β_t | % | β_t = 2μ_0⟨p⟩/B_t² |
| 归一化比压 | β_N | — | β_N = β_t[%]·a[m]·B_t[T]/I_p[MA] |
| 内电感 | l_i | — | 电流分布自感 |
| 边缘安全因子 | q_95 | — | ψ_N = 0.95 处 q |
| 轴上安全因子 | q_0 | — | 磁轴 q |
| 等离子体体积 | V_p | m³ | 磁面体积积分 |
| 表面积 | S_p | m² | |
| 拉长比 / 三角变形 | κ, δ | — | 边界几何派生 |

## 2. 剖面量 (1D profiles on ψ grid)

| 量 | 符号 | 单位 | 说明 |
|----|------|------|------|
| 极向磁通网格 | ψ (psirz) | Wb/rad | nw×nh 二维网格 |
| 安全因子剖面 | q(ψ) (qpsi) | — | q = dΦ/dψ |
| 压强剖面 | p(ψ) (pres) | Pa | 动理压强 |
| 环向通量函数 | F(ψ)=R·B_φ (fpol) | T·m | |
| FF' | ffprim | — | F·dF/dψ |
| p' | pprime | Pa/(Wb/rad) | dp/dψ |
| 边界点列 | (R,Z) nbbbs | m | LCFS 轮廓 |
| 限制器点列 | (R,Z) limitr | m | 限制器轮廓 |

## 3. 派生与换算 (Derived)

- ψ_N = (ψ − ψ_axis)/(ψ_bry − ψ_axis)；ρ_tor = sqrt(Φ/Φ_edge)，Φ = ∫ q dψ（
  `../fusion-shared/core/data-formats.md` §1.3）。
- 磁剪切 s = (r/q)(dq/dr)；磁面几何 R(ψ,θ)、Z(ψ,θ) 由 ψ 等值线追踪。
- β 家族勿混：β_p、β_t(%)、β_N 是三个不同量（`../fusion-shared/core/parameter-definitions.md`
  §7 红线）。

## 4. 版本与溯源 (Version & provenance)

- 记录平衡代码与版本（EFIT01 / EFIT02 / LIUQE 的 run 号）与时间片；不同版本不可混用
  （`static/core/stance.md` §1）。
- 记录约束输入（磁探针、MSE、压强约束等）与误差；MSE 约束态的 q 剖面与无 MSE 的不同。
- 读取时优先 MDSplus 节点 `\EFIT01::TOP.RESULTS.A_EQDSK` 的 units/error 属性，勿假设单位
  （`../fusion-shared/core/data-formats.md` §2.3）。

## 5. 常见陷阱

- 压强单位 Pa 还是 kPa：G-file 内为 Pa，展示常用 kPa，换算 1 kPa = 10³ Pa。
- 磁通单位 Wb/rad：ψ 是单位弧度磁通，与 Wb 差 2π 因子，积分/换算时注意。
- q_95 是插值到 ψ_N=0.95，勿拿 qpsi 最后一个点（那是边界 q_a）当 q_95。
- l_i 有不同定义（l_i(1)、l_i(3)），引用写明定义。
