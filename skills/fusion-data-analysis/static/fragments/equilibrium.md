# 平衡重建分析 (Equilibrium Reconstruction)

覆盖：EFIT/LIUQE 输出解析、G-file 读取、磁面几何（ψ_N / ρ_tor、r/a、κ、δ、V_p）、
q-profile、磁剪切 s、通量坐标映射。术语以 `../../fusion-shared/core/terminology-ledger.md`
为准，参数定义以 `../../fusion-shared/core/parameter-definitions.md` 为准，G-EQDSK 字段逐行
说明见 `../../references/gfile-format.md`，EFIT 输出量清单见 `../../references/efit-output-spec.md`。

## 1. 输入与平衡版本核对

- 先核对平衡代码与版本：EFIT（DIII-D/EAST/KSTAR 常用，含 EFIT01/EFIT02 等重构 run）或
  LIUQE（JET/TCV）。同一 shot 不同版本平衡不可混用（stance §1）。
- G-EQDSK 文件名常为 `g<shot>.<time>`（如 `g060000.03000`），内含标识串（48 字符）记录
  shot/time/机器/版本，读取后先打印核对。

## 2. G-file 读取

- 用 `../../scripts/read_eqdsk.py`（纯标准库，无需 MDSplus/OMFIT）解析：
  `python read_eqdsk.py g060000.03000 [--json]`。
- 返回：ψ 网格 `psirz(nw, nh)`、`qpsi(nw)`、`pres(nw)`、`fpol(nw)`、`ffprim`、`pprime`、
  边界/限制器 (R,Z) 点列、全局量（rmaxis/zmaxis、psimag/psibry、bcentr、ip）。
- 字段逐行布局与单位（长度 m、磁通 Wb/rad、压强 Pa、磁场 T）见 `references/gfile-format.md`。

## 3. 通量坐标 (Flux coordinates)

- 归一化极向磁通：ψ_N = (ψ − ψ_axis) / (ψ_boundary − ψ_axis)，ψ_axis = psimag，
  ψ_boundary = psibry。
- 归一化环向磁通平方根：ρ_tor = sqrt((Φ − Φ_axis)/(Φ_edge − Φ_axis))，
  其中环向磁通 Φ(ψ) = ∫_0^ψ q(ψ′) dψ′，用 qpsi 沿 ψ 网格做梯形积分；轴上 Φ_axis = 0，
  边界 Φ_edge = Φ(ψ_bry)。
- 磁剪切：s = (r/q)(dq/dr)，用 ρ_tor 作 r 时 s = (ρ_tor/q)(dq/dρ_tor)；由 qpsi 数值微分
  （注意轴上 q 平滑，勿在边界外插）。
- 声明口径：ψ_N 与 ρ_tor 数值不同；剖面绑定哪个坐标，全文一致。

## 4. 磁面几何 (Flux-surface geometry)

由 ψ 等值线追踪得到每个磁面的 R(ψ,θ)、Z(ψ,θ)，再派生：

- r/a：最外闭合磁面（LCFS）中平面半宽与 a 之比（a 取 LCFS 中平面半宽）。
- 拉长比 κ = 磁面垂直半轴 / 水平半轴；三角变形 δ = 顶部/底部内移量 / 水平半轴（上下分
  δ_u / δ_l）。简单近似可由边界点列取 Z 极值与中平面 R 范围估算，但正式值应做等值线追踪。
- V_p（等离子体体积）与 S_p（表面积）由磁面几何积分得到。

## 5. q-profile 与磁剪切

- q(ψ) = dΦ/dψ，直接读 qpsi；磁轴上 q_0 = qpsi[0]，边缘 q_95 = qpsi 在 ψ_N = 0.95 处的
  插值，q_a（LCFS）= qpsi[−1]。
- 磁剪切 s = (r/q)(dq/dr) 刻画 q 剖面斜率：低剪切区（s→0）与有理面（q = m/n）重合处易出现
  撕裂模/NTM，与 `mhd-stability.md` 联动。
- 输出剖面图：q 与 s 对 ρ_tor，标注 q_0、q_95、q_min 与主要有理面位置（q=1, 1.5, 2, 3）。

## 6. 派生比压与电感

- 压强剖面 pres(ψ) 与 fpol(ψ)=R·B_φ 直接读。
- β_p（极向比压）、β_t（环向比压）、l_i（内电感）由 pres/fpol/pprime 积分得到；定义见
  `../../fusion-shared/core/parameter-definitions.md`，口径（β_t 用 %、β_N 换算）见 stance §7。
- β_N = β_t[%] · a[m] · B_t[T] / I_p[MA]；a、B_t、I_p 取同一平衡的口径。

## 7. 输出与 QA

- 报告：平衡代码/版本/shot/time、ψ_N↔ρ_tor 映射、q_0/q_95/q_min、κ、δ、β_p/β_t/β_N、
  l_i、V_p，均带来源与口径。
- 与 `../../fusion-shared/core/consistency-sweep.md` 对账：β 家族勿混、q_95≠q_0、坐标口径全文一致。
- 能量守恒（若继续输运）见 `transport.md` 与 `../../references/power-balance-formula.md`。
