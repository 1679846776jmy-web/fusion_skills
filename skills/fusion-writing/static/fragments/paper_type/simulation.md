# 模拟论文写作规范 (Simulation Fusion Paper Playbook)

适用于以数值模拟为核心证据的聚变论文：输运（TGLF/NEO/TGYRO）、平衡重建（EFIT/LIUQE）、MHD（MARS/NOVA/PEST）、边缘（SOLPS-ITER/EMC3-EIRENE）、全装置集成模拟等。

## 1. 模型方程 (Model equations)

- 在方法段给出**支配方程组**，而非只列代码名：输运用漂移波/回旋动理学方程组（gyrokinetic Vlasov–Poisson），平衡用 Grad-Shafranov 方程，MHD 用理想/电阻 MHD 方程。
- 写清**闭合假设**：准中性、`n_e = n_i`、静态平衡、碰撞算符（Krook/Fokker–Planck）、杂质处理方式。
- 写清**边界条件**：`q_95` 窗口、`ρ_tor` 网格端点、偏滤器靶板鞘层条件（Bohm 判据）。

## 2. 数值方法 (Numerical method)

- 离散格式（有限差分/有限元/谱方法、显式/隐式、时间步长）。
- 求解器与迭代收敛判据（残差阈值）。
- 代码名称与版本号（如 `TGLF v3`、`SOLPS-ITER 3.0.8`），版本差异会影响结果，必须标注。

## 3. 网格与收敛性 (Grid & convergence)

- **网格无关性**：给出至少两个网格分辨率（如 `ρ` 方向 `N_ρ = 64 / 128 / 256`）的结果对比，说明结论不随网格变化。
- **时间步收敛**：对瞬态模拟给出时间步长扫描。
- 径向坐标口径统一：`ρ = ρ_tor = sqrt((Φ−Φ_axis)/(Φ_L−Φ_axis))` 或 `r/a`，全文只选一种并说明（见 parameter-definitions）。

## 4. 基准验证 (Benchmark & validation)

- **代码间验证 (verification)**：与解析解或标准算例对比（如与 `GENE`/`GYRO` 的 Cyclone base case、与 `EFIT` 对比 `LIUQE` 平衡）。
- **实验验证 (validation)**：把模拟剖面与实验 `T_e(r)`、`n_e(r)`、`q(r)`、`λ_q` 对比，量化偏差（如 RMS、相对误差）。
- 引用基准来源，勿声称"与实验吻合"而不给量化对比图。

## 5. 参数与单位

- 归一化量写清定义：`R/L_T = −R ∇T/T`、`β_N`、`ρ_*`（回旋半径与小半径之比）。
- 输运系数单位 `m²/s`（`χ_e`、`χ_i`、`D`）；梯度标长单位 `m`。
- 术语遵守 terminology-ledger（`χ_e` 用希腊字母 chi，下标 e 斜体）。

## 6. 模拟论文常见红线

- **勿只报代码名不报方程**：审稿人需要能复现模型。
- **勿隐藏收敛性问题**：未收敛、网格依赖、数值耗散要如实报告。
- **勿 over-claim 物理发现**：区分"代码预测"与"实验证实"；模拟结果用 `predict/suggest`，实验证实才用 `show/demonstrate`。
- **勿混验证与确认**：benchmark（对代码）与 validation（对实验）分开论述。
