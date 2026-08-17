# 聚变 Python 绘图工具 (Fusion Python Plotting Tools)

聚变专用 Python 生态的绘图与数据读取参考。通用 matplotlib 约定见 `references/api.md` 与 `static/fragments/backend/python.md`。

## 1. eqdsk / G-file 读取 (eqdsk / G-file readers)

- **omfit_eqdsk**（OMFIT 生态）：`OMFITgeqdsk` 类读取 G-EQDSK 平衡文件，得到 `psiRZ`（极向磁通网格）、`qpsi`（q 剖面）、`F`（极向电流流函数）、`pres`（压强剖面）、`gEQDSK` 对象。
  ```python
  from omfit_classes.omfit_eqdsk import OMFITgeqdsk
  eq = OMFITgeqdsk("g123456.01000")
  R, Z = eq["R"], eq["Z"]                 # 网格坐标
  psiRZ = eq["PSIRZ"]                     # 极向磁通 ψ(R,Z)
  qpsi  = eq["QPSI"]                      # q(ψ)
  ```
- **freegs**：开源 Grad-Shafranov 平衡求解器，可做快速平衡重建/教学与磁面几何计算；`freegs.machine` 定义线圈，`freegs.equilibrium` 求解 ψ(R,Z)。
  ```python
  from freegs import Equilibrium, Machine
  eq = Equilibrium(tokamak)
  eq.solve()
  # 用 eq.psiRZ, eq.q(), eq.fluxSurfaces() 取磁面几何
  ```
- **efit 解析**：G-EQDSK 前几行元数据（`nw`, `nh`, `rdim`, `zdim`, `rcentr`, `bcentr`, `rleft`, `zmid` …）按标准格式解析；自己写解析器时注意 Fortran 定宽字段（`4i5`、`5e16.9`）。

## 2. 磁面几何计算 (Flux-surface geometry)

- 由 ψ(R,Z) 求归一化极向磁通 `ψ_N` 或 `ρ_tor = sqrt((ψ−ψ_axis)/(ψ_LCFS−ψ_axis))`。
- 用 `matplotlib.pyplot.contour` 画磁面，`contour` 层值按 ψ_N 等距取 0.1~0.9。
- 计算 `q(ρ)`、磁剪切 `s = (r/q)(dq/dr)`、`κ`、`δ` 时注意坐标口径一致。

## 3. matplotlib 等离子体专用绘图 (Plasma-specific matplotlib)

- **双 y 轴剖面**：`fig, ax1 = plt.subplots(); ax2 = ax1.twinx()`，标注两侧轴名与单位。
- **时间堆叠面板**：`plt.subplots(nrows=6, sharex=True)`，底部一个时间轴；用 `ax.axvline` 标 L-H 转换/ELM/破裂。
- **运行空间图**：`ax.scatter(β_N, l_i)` 叠加 `ax.plot`/`axhline` 画极限线；用 `ax.annotate` 标稳定区/不稳定区。
- **偏滤器热流**：红外数据用 `imshow`（`cmap='inferno'`）+ 剖面 `plot(q_∥ vs R)` 上下双面板。
- **误差**：剖面叠加 `fill_between` 置信带；数据点用 `errorbar` 标注测量不确定度。

## 4. 数据格式约定 (Data-format conventions)

- MDSplus（`mdsplus` 包）读 shot/tree 信号：`conn = mdsplus.Connection("server"); conn.openTree("east", shot)`。
- 常见 ASCII 剖面列格式：`ρ | T_e | n_e | q | …`，首行注释列名与单位。
- 平衡、剖面、诊断数据对 `ρ_tor` 对齐后再画（插值到统一网格，记录插值规则）。
- 元数据（shot、time、`I_p`、`B_t`、`n_e`、诊断、代码版本）随图保存，供图注自包含。

## 5. 依赖与红线

- 依赖：`numpy`, `scipy`, `matplotlib`, `seaborn`（可选）, `omfit_classes`（OMFIT）, `freegs`, `mdsplus`（可选）。
- **红线**：eqdsk 元数据与剖面数值引用前核对；平衡 `q_95`、`β_N`、`κ`、`δ` 与正文数值一致（见 consistency-sweep）；勿把未标定计数当绝对量画；剖面单位全文统一。
