# 通用分析工作流 (General Analysis Workflow)

八步端到端工作流。每个 `analysis_type` fragment 在此骨架上扩展其专属步骤；本文件是通用骨架
与输出格式。术语以 `../../fusion-shared/core/terminology-ledger.md` 为准，参数定义以
`../../fusion-shared/core/parameter-definitions.md` 为准。

## Step 1 — 入参确认 (Intake)

收集并确认四要素：

| 要素 | 说明 |
|------|------|
| machine | 装置名（EAST/DIII-D/KSTAR/JET/ITER/CFETR …），参数查 `../../fusion-shared/core/machine-database.md` |
| shot | 放电号（多放电统计列出全部） |
| time | 时间窗口（如平顶期 t=3.0–5.0 s），平顶判定依据 |
| diagnostic | 数据来源诊断/代码（TS/ECE/CXRS/bolometry/MSE/EFIT/TGLF/NEO …） |

缺任一要素即停下补齐，不得开始分析。核对平衡版本（EFIT01/EFIT02/LIUQE run）与标定版本。

## Step 2 — 载入平衡 (Load equilibrium)

- 读 G-EQDSK（`../../scripts/read_eqdsk.py` 或 `../../references/gfile-format.md` 手动解析），得到
  ψ 网格、q(ψ)、pres(ψ)、fpol(ψ)、边界 (R,Z) 点列。
- 从 EFIT/LIUQE 输出取全局量 β_p、β_t、β_N、l_i、q_95、q_0（字段见
  `../../references/efit-output-spec.md`）。
- 锁定 ψ_N 与 ρ_tor 坐标：ψ_N = (ψ − ψ_axis)/(ψ_bry − ψ_axis)；
  ρ_tor = sqrt(Φ/Φ_edge)，Φ 由 ∫ q dψ 积分得到。全文只用一个口径。

## Step 3 — 数据映射到通量坐标 (Map to flux coordinates)

- 把诊断剖面（常在 (R,Z) 或 (R,time) 网格）映射到 ψ_N / ρ_tor：用磁面几何 R(ψ,θ)、Z(ψ,θ)
  或等值线追踪做 R→ρ 映射。
- 记录映射方式（中平面 R↔ρ、等值线追踪、几何平均）与误差；高拉长比位形勿用"中平面 R 直接
  当半径"的粗近似，须声明。
- 时间对齐：诊断时间基对齐到同一平衡时间片。

## Step 4 — 剖面拟合与梯度 (Profile fit + gradient)

- 对 T_e / T_i / n_e / rotation 剖面拟合（多项式 / tanh / mtanh / Gaussian 选择见
  `../fragments/profile.md`），用 `../../scripts/fit_profile.py`。
- 输出拟合参数 + 协方差 + 残差 + χ²；计算梯度标长 R/L_T = −R ∇T/T（同样 R/L_n）。
- 剖面对齐与插值：不同诊断空间网格统一到同一 ρ 网格，注明插值方法与边界处理。

## Step 5 — 输运 / 功率平衡 (Transport / power balance)

- 功率平衡：P_loss = P_ohm + P_aux − dW/dt − P_rad，逐项来源与单位（
  `../../references/power-balance-formula.md`，脚本 `../../scripts/power_balance.py`）。
- 粒子平衡与有效输运系数 χ_eff / D_eff 推导（`../fragments/transport.md`）。
- 若需 TGLF/NEO 对比，用 `../../references/tglf-neo-comparison.md`。

## Step 6 — MHD / 边缘分析 (MHD / edge, as requested)

- 按需执行 m/n 模式识别、no-wall/with-wall β_N、RWM、ELM 分类（
  `../fragments/mhd-stability.md`），或 H/L-mode 识别、ELM 统计、pedestal 提取、SOL
  参数（`../fragments/edge-plasma.md`）。

## Step 7 — 一致性 QA (Consistency sweep)

对照 `../../fusion-shared/core/consistency-sweep.md` 做收尾审计：

- 术语/符号/单位/缩写全文一致（H-mode、ELM、SOL、T_e、q_95、β_N …）。
- 关键量三处对账：摘要 = 正文 = 图/表。
- 能量守恒闭合检查（stance §8）；单位换算检查（1 keV ≈ 1.16×10^7 K 等）。
- 平衡版本与坐标口径贯穿全文一致。

## Step 8 — 报告 (Report)

输出格式固定为：

1. **输入**：machine / shot / time / 诊断 / 平衡版本 / 坐标口径。
2. **结果**：每个物理量 = 数值 ± 不确定度 + 单位，定义式与来源诊断。
3. **方法**：拟合模型与参数、映射方式、误差传播方式、脚本/代码版本。
4. **闭合与 QA**：功率平衡残差、一致性检查结论（Blocking/Major/Minor）。
5. **限制**：未覆盖项、系统误差、外推假设、可复现性说明。

中文用户场景给出中英对照关键术语（首现全称 + 中文 + 缩写）。
