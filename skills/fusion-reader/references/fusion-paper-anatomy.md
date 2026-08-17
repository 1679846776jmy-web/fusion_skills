# 聚变论文结构阅读法 (Fusion Paper Anatomy)

作为 `fusion-reader` 的阅读辅助（配合 `references/article-anatomy.md` 的通用论证结构
标注），帮助读者在聚变论文中快速定位关键信息。术语以
`../../fusion-shared/core/terminology-ledger.md` 为准，装置参数以
`../../fusion-shared/core/machine-database.md` 为准。

> 本文件是**结构定位辅助**，不是摘要授权；`static/core/principles.md` 的契约仍成立：
> 逐段翻译、保留中英对照、不降级为摘要。

## 1. 摘要三要素 (Abstract triad)

聚变实验论文的摘要几乎总是回答三件事，缺一即提示信息不全：

| 要素 | 关键问题 | 常见表达 |
|------|----------|----------|
| 装置 (Device) | 在哪个装置上做？ | on EAST / DIII-D / KSTAR / JET / W7-X / NIF …（或 tokamak/stellarator/ICF） |
| 放电 (Discharge) | 什么位形/参数下？ | H-mode / L-mode，I_p、B_t、n_e/n_GW、P_aux，q_95、β_N，shot number |
| 诊断 (Diagnostic) | 用什么测的？ | Thomson scattering、ECE、CXRS、MSE、bolometry、reflectometry … |

- 读摘要时把这三要素摘出来，填入参数表（见 `references/fusion-parameter-extraction.md`）。
- 若摘要未给出放电参数，通常落在方法/实验段或表格里，不要臆测。

## 2. 实验段阅读法（装置 → 诊断 → 放电 → 分析）

实验论文的"实验装置与方法"段通常按固定顺序展开：

```
装置 (machine & geometry)
  └─ 位形 (equilibrium/shaping): R_0、a、κ、δ、SN/DN、divertor/limiter
      └─ 加热与电流驱动 (heating & current drive): NBI/ECRH/ICRH/LHCD, P_aux, f_BS
          └─ 诊断 (diagnostics): 诊断名 + 空间/时间分辨率 + 标定
              └─ 放电选取 (discharge selection): shot 列表, 参数窗口, 可重复性
                  └─ 分析方法 (analysis): 剖面拟合, 平衡重建 (EFIT/LIUQE), 误差
```

- **装置段**：记录 R_0、a、B_t、I_p 上限、壁材料（W/Be/Mo/锂化），对照 machine-database 核对版本。
- **位形段**：注意 κ、δ、SN/DN/LSN/USN、X-point，这些决定平衡与稳定性解读。
- **诊断段**：每个诊断给出分辨率与标定来源（绝对/相对标定），是结果可信度的前提。
- **放电选取段**：看"为什么选这些 shot"（参数窗口、稳态时长、可重复性），是判断结论泛化性的关键。

## 3. 结果段阅读法（剖面 / 稳定性 / 输运）

结果段按物理主题组织，三类图的阅读重点不同：

| 图类型 | 阅读要点 | 常见坐标/量 |
|--------|----------|-------------|
| 剖面图 (profiles) | 径向分布形状、梯度、台基 (pedestal) 位置与高度 | T_e、T_i、n_e vs ρ/r/a；R/L_T、R/L_n |
| 稳定性图 (stability) | 模数 m/n、有理面位置 (q=m/n)、β_N vs 极限、ELM 行为 | β_N、q_95、β_N^no-wall/with-wall、磁岛宽度 |
| 输运图 (transport) | 功率平衡、扩散系数、约束增强因子、定标律 | P_ohm、P_aux、P_rad、τ_E、χ_e、χ_i、H98(y,2) |

- **剖面图**：先看坐标是 ρ（归一化极向磁通）还是 r/a，二者不可混用；台基参数 (T_ped、n_ped、Δ_ped) 是 H-mode 结果的核心。
- **稳定性图**：把 m/n 模数、q 有理面、β_N 极限对应起来；"无壁/有壁 β_N 极限"是两回事（见 parameter-definitions 定义红线）。
- **输运图**：功率平衡口径（W_th/(P_heat−dW/dt) vs W_th/P_loss）影响 τ_E 数值，读图前先看作者采用的 τ_E 定义；H 因子需写明基准定标律（IPB98(y,2) 等）。

## 4. 结论与讨论段

- 结论段重述"装置 + 放电 + 关键参数 + 主要结果"，可与摘要三要素互相印证。
- 讨论段看局限句（limitations）：样本放电数、参数窗口外推、诊断系统误差、模型假设。
- 与 `article-anatomy.md` 一致：图注末句若给推断结论，标注为"解读"而非"描述"。

## 5. 中文阅读提示

- 摘要先抓"装置/放电/诊断"三要素，再去读结果数字，避免被摘要修辞带偏。
- 实验段按"装置→诊断→放电→分析"顺序找信息；剖面/稳定性/输运三类图各有阅读重点。
- 参数符号（q_95、β_N、T_e 等）与单位口径必须与 `parameter-definitions.md` 对齐，不自行换算口径。
- 装置参数引用前回 `machine-database.md` 核对设计值/运行值与版本。
